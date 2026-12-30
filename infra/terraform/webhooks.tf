resource "aws_sqs_queue" "webhook_dlq" {
  name                      = "merchant-webhooks-dlq"
  message_retention_seconds = 1209600
}

resource "aws_sqs_queue" "webhooks" {
  name                       = "merchant-webhooks"
  visibility_timeout_seconds = 60
  kms_master_key_id          = "alias/aws/sqs"
  redrive_policy = jsonencode({
    deadLetterTargetArn = aws_sqs_queue.webhook_dlq.arn
    maxReceiveCount     = 3
  })
}

resource "aws_ecs_task_definition" "webhook_dispatcher" {
  family                   = "merchant-webhook-dispatcher"
  requires_compatibilities = ["FARGATE"]
  network_mode             = "awsvpc"
  cpu                      = 256
  memory                   = 512
  container_definitions = jsonencode([{
    name        = "dispatcher"
    image       = "${var.ecr_repo}:${var.image_tag}"
    command     = ["python", "-m", "merchant_api.webhooks.dispatcher"]
    environment = [{ name = "WEBHOOK_QUEUE_URL", value = aws_sqs_queue.webhooks.url }]
  }])
}

resource "aws_ecs_service" "webhook_dispatcher" {
  name            = "merchant-webhook-dispatcher"
  cluster         = aws_ecs_cluster.main.id
  task_definition = aws_ecs_task_definition.webhook_dispatcher.arn
  desired_count   = 2
  launch_type     = "FARGATE"

  network_configuration {
    subnets         = var.private_subnet_ids
    security_groups = [aws_security_group.webhook_dispatcher.id]
  }
}
