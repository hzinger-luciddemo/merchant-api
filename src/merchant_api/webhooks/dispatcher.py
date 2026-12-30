"""Webhook Dispatcher: consumes order events from SQS and delivers signed webhooks to partners (EG-3)."""
import json
import os
import time

import boto3
import httpx

from merchant_api.webhooks.signing import sign
from merchant_api.webhooks.ssrf import validate_destination

sqs = boto3.client("sqs")
QUEUE_URL = os.environ["WEBHOOK_QUEUE_URL"]
MAX_ATTEMPTS = 3


def deliver(url: str, secret: str, payload: dict) -> bool:
    validate_destination(url)  # blocks private, loopback and metadata addresses (SSRF)
    body = json.dumps(payload)
    for attempt in range(MAX_ATTEMPTS):
        resp = httpx.post(url, content=body, timeout=5,
                          headers={"X-Signature": sign(secret, body), "Content-Type": "application/json"})
        if resp.status_code < 300:
            return True
        time.sleep(2 ** attempt)
    return False


def poll() -> None:
    while True:
        msgs = sqs.receive_message(QueueUrl=QUEUE_URL, MaxNumberOfMessages=10, WaitTimeSeconds=20)
        for m in msgs.get("Messages", []):
            event = json.loads(m["Body"])
            if deliver(event["url"], event["secret"], event["payload"]):
                sqs.delete_message(QueueUrl=QUEUE_URL, ReceiptHandle=m["ReceiptHandle"])
