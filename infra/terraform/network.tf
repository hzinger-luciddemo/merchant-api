# EG-3: webhook delivery to partner-hosted endpoints over HTTPS via NAT. Owner: application-eng
# Destinations are validated in code (SSRF) because partner hosts are customer-supplied.
resource "aws_security_group" "webhook_dispatcher" {
  name   = "merchant-webhook-dispatcher"
  vpc_id = var.vpc_id

  egress {
    description = "HTTPS to partner webhook endpoints via NAT"
    from_port   = 443
    to_port     = 443
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
}

resource "aws_security_group" "alb" {
  name   = "merchant-api-alb"
  vpc_id = var.vpc_id

  # IN-1: merchants over the internet
  ingress {
    from_port   = 443
    to_port     = 443
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
}

resource "aws_security_group" "api_tasks" {
  name   = "merchant-api-tasks"
  vpc_id = var.vpc_id

  # IN-3: only the ALB can reach the tasks
  ingress {
    from_port       = 8080
    to_port         = 8080
    protocol        = "tcp"
    security_groups = [aws_security_group.alb.id]
  }

  # EG-1 / EG-2: payment provider and Auth0 JWKS via NAT. Owner: application-eng
  egress {
    description = "HTTPS egress via NAT, restricted by the firewall allow-list"
    from_port   = 443
    to_port     = 443
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
}
