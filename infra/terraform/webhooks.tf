resource "aws_sqs_queue" "webhooks_dlq" {
  name                      = "merchant-order-webhooks-dlq"
  message_retention_seconds = 1209600
}

resource "aws_sqs_queue" "webhooks" {
  name                       = "merchant-order-webhooks"
  visibility_timeout_seconds = 60
  redrive_policy = jsonencode({
    deadLetterTargetArn = aws_sqs_queue.webhooks_dlq.arn
    maxReceiveCount     = 3
  })
}

resource "aws_iam_role" "webhook_dispatcher" {
  name = "merchant-api-webhook-dispatcher"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect = "Allow"
      Principal = {
        Service = "ecs-tasks.amazonaws.com"
      }
      Action = "sts:AssumeRole"
    }]
  })
}

resource "aws_iam_role_policy" "webhook_dispatcher" {
  name = "merchant-api-webhook-dispatcher"
  role = aws_iam_role.webhook_dispatcher.id

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect = "Allow"
      Action = [
        "sqs:ReceiveMessage",
        "sqs:DeleteMessage",
        "sqs:GetQueueAttributes"
      ]
      Resource = aws_sqs_queue.webhooks.arn
    }]
  })
}

resource "aws_ecs_task_definition" "webhook_dispatcher" {
  family                   = "merchant-api-webhook-dispatcher"
  requires_compatibilities = ["FARGATE"]
  network_mode             = "awsvpc"
  cpu                      = 256
  memory                   = 512
  execution_role_arn       = aws_iam_role.webhook_dispatcher.arn
  task_role_arn            = aws_iam_role.webhook_dispatcher.arn

  container_definitions = jsonencode([{
    name  = "webhook-dispatcher"
    image = "${var.ecr_repo}:${var.image_tag}"
    environment = [{
      name  = "WEBHOOK_QUEUE_URL"
      value = aws_sqs_queue.webhooks.url
    }]
  }])
}

resource "aws_ecs_service" "webhook_dispatcher" {
  name            = "merchant-api-webhook-dispatcher"
  cluster         = aws_ecs_cluster.main.id
  task_definition = aws_ecs_task_definition.webhook_dispatcher.arn
  desired_count   = 2
  launch_type     = "FARGATE"

  network_configuration {
    subnets         = var.private_subnet_ids
    security_groups = [aws_security_group.webhook_dispatcher.id]
  }
}
