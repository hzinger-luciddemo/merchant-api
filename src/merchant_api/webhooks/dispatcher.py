"""Receive order events from SQS and deliver signed webhooks."""
import json
import os
import time

import boto3
import httpx

from merchant_api.webhooks.signing import sign_payload
from merchant_api.webhooks.ssrf import validate_target_url

QUEUE_URL = os.environ.get("WEBHOOK_QUEUE_URL", "")
MAX_ATTEMPTS = 3


def deliver(webhook_url: str, secret: str, event: dict) -> httpx.Response:
    """Deliver one event with three attempts and a signed JSON payload."""
    validate_target_url(webhook_url)
    payload = json.dumps(event, separators=(",", ":"), sort_keys=True).encode("utf-8")
    signature = sign_payload(payload, secret)
    headers = {"Content-Type": "application/json", "X-Merchant-Webhook-Signature": f"sha256={signature}"}

    with httpx.Client(timeout=10) as client:
        for attempt in range(MAX_ATTEMPTS):
            response = client.post(webhook_url, content=payload, headers=headers)
            if response.is_success:
                return response
            if attempt < MAX_ATTEMPTS - 1:
                time.sleep(2**attempt)
    return response


def dispatch_pending_events() -> None:
    """Poll the webhook SQS queue and deliver partner events."""
    if not QUEUE_URL:
        raise RuntimeError("WEBHOOK_QUEUE_URL is required")

    sqs = boto3.client("sqs")
    messages = sqs.receive_message(
        QueueUrl=QUEUE_URL,
        MaxNumberOfMessages=10,
        WaitTimeSeconds=20,
    ).get("Messages", [])

    for message in messages:
        event = json.loads(message["Body"])
        delivery = event.get("delivery", {})
        response = deliver(delivery["target_url"], delivery["secret"], event)
        if response.is_success:
            sqs.delete_message(
                QueueUrl=QUEUE_URL,
                ReceiptHandle=message["ReceiptHandle"],
            )
