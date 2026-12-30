resource "aws_db_instance" "orders" {
  identifier              = "merchant-orders"
  engine                  = "postgres"
  engine_version          = "16.3"
  instance_class          = "db.r6g.large"
  allocated_storage       = 200
  storage_encrypted       = true
  publicly_accessible     = false
  vpc_security_group_ids  = [aws_security_group.db.id]
  backup_retention_period = 14
}

resource "aws_elasticache_replication_group" "cache" {
  replication_group_id       = "merchant-cache"
  description                = "Response cache"
  engine                     = "redis"
  node_type                  = "cache.t4g.small"
  transit_encryption_enabled = true
}
