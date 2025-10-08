# ============================================================================
# IA2GOOD Platform - Terraform Outputs
# Export important resource information for use by other systems
# ============================================================================

# ============================================================================
# VPC Outputs
# ============================================================================

output "vpc_id" {
  description = "ID of the VPC"
  value       = module.vpc.vpc_id
}

output "vpc_cidr" {
  description = "CIDR block of the VPC"
  value       = module.vpc.vpc_cidr_block
}

output "private_subnets" {
  description = "List of private subnet IDs"
  value       = module.vpc.private_subnets
}

output "public_subnets" {
  description = "List of public subnet IDs"
  value       = module.vpc.public_subnets
}

output "nat_gateway_ips" {
  description = "List of NAT Gateway public IPs"
  value       = module.vpc.nat_public_ips
}

# ============================================================================
# EKS Cluster Outputs
# ============================================================================

output "eks_cluster_id" {
  description = "EKS cluster ID"
  value       = module.eks.cluster_id
}

output "eks_cluster_name" {
  description = "EKS cluster name"
  value       = module.eks.cluster_name
}

output "eks_cluster_endpoint" {
  description = "Endpoint for EKS control plane"
  value       = module.eks.cluster_endpoint
}

output "eks_cluster_certificate_authority_data" {
  description = "Base64 encoded certificate data for EKS cluster"
  value       = module.eks.cluster_certificate_authority_data
  sensitive   = true
}

output "eks_cluster_security_group_id" {
  description = "Security group ID attached to the EKS cluster"
  value       = module.eks.cluster_security_group_id
}

output "eks_cluster_version" {
  description = "Kubernetes version of the EKS cluster"
  value       = module.eks.cluster_version
}

output "eks_node_groups" {
  description = "Map of EKS managed node groups"
  value       = module.eks.eks_managed_node_groups
}

# ============================================================================
# RDS PostgreSQL Outputs
# ============================================================================

output "rds_instance_id" {
  description = "RDS instance ID"
  value       = module.rds.db_instance_id
}

output "rds_endpoint" {
  description = "Connection endpoint for RDS PostgreSQL"
  value       = module.rds.db_instance_endpoint
  sensitive   = true
}

output "rds_port" {
  description = "Port on which RDS PostgreSQL is listening"
  value       = module.rds.db_instance_port
}

output "rds_database_name" {
  description = "Name of the PostgreSQL database"
  value       = module.rds.db_instance_name
}

output "rds_address" {
  description = "Address of the RDS instance"
  value       = module.rds.db_instance_address
  sensitive   = true
}

output "rds_arn" {
  description = "ARN of the RDS instance"
  value       = module.rds.db_instance_arn
}

# ============================================================================
# ElastiCache Redis Outputs
# ============================================================================

output "redis_cluster_id" {
  description = "ElastiCache Redis cluster ID"
  value       = module.redis.cluster_id
}

output "redis_endpoint" {
  description = "Connection endpoint for ElastiCache Redis"
  value       = module.redis.cluster_cache_nodes[0].address
  sensitive   = true
}

output "redis_port" {
  description = "Port on which Redis is listening"
  value       = module.redis.cluster_cache_nodes[0].port
}

output "redis_configuration_endpoint" {
  description = "Configuration endpoint for Redis cluster"
  value       = module.redis.cluster_configuration_endpoint
  sensitive   = true
}

# ============================================================================
# S3 Bucket Outputs
# ============================================================================

output "s3_bucket_files_name" {
  description = "Name of the S3 bucket for application files"
  value       = aws_s3_bucket.app_files.bucket
}

output "s3_bucket_files_arn" {
  description = "ARN of the S3 bucket for application files"
  value       = aws_s3_bucket.app_files.arn
}

output "s3_bucket_backups_name" {
  description = "Name of the S3 bucket for backups"
  value       = aws_s3_bucket.backups.bucket
}

output "s3_bucket_backups_arn" {
  description = "ARN of the S3 bucket for backups"
  value       = aws_s3_bucket.backups.arn
}

# ============================================================================
# Security Group Outputs
# ============================================================================

output "rds_security_group_id" {
  description = "ID of the security group for RDS"
  value       = aws_security_group.rds.id
}

output "redis_security_group_id" {
  description = "ID of the security group for Redis"
  value       = aws_security_group.redis.id
}

# ============================================================================
# CloudWatch Log Group Outputs
# ============================================================================

output "cloudwatch_log_group_name" {
  description = "Name of the CloudWatch log group"
  value       = aws_cloudwatch_log_group.app_logs.name
}

output "cloudwatch_log_group_arn" {
  description = "ARN of the CloudWatch log group"
  value       = aws_cloudwatch_log_group.app_logs.arn
}

# ============================================================================
# Connection Strings (Formatted for application use)
# ============================================================================

output "database_connection_string" {
  description = "PostgreSQL connection string for applications"
  value       = "postgresql://${var.db_username}:CHANGE_PASSWORD@${module.rds.db_instance_endpoint}/${var.db_name}"
  sensitive   = true
}

output "redis_connection_string" {
  description = "Redis connection string for applications"
  value       = "redis://${module.redis.cluster_cache_nodes[0].address}:${module.redis.cluster_cache_nodes[0].port}/0"
  sensitive   = true
}

# ============================================================================
# Kubernetes Configuration
# ============================================================================

output "kubectl_config_command" {
  description = "Command to configure kubectl for the EKS cluster"
  value       = "aws eks update-kubeconfig --region ${var.aws_region} --name ${module.eks.cluster_name}"
}

output "kubeconfig" {
  description = "kubectl config as generated by the module"
  value = {
    cluster_name                   = module.eks.cluster_name
    cluster_endpoint              = module.eks.cluster_endpoint
    cluster_certificate_authority = module.eks.cluster_certificate_authority_data
  }
  sensitive = true
}

# ============================================================================
# Summary Output
# ============================================================================

output "infrastructure_summary" {
  description = "Summary of deployed infrastructure"
  value = {
    environment     = var.environment
    region          = var.aws_region
    vpc_id          = module.vpc.vpc_id
    eks_cluster     = module.eks.cluster_name
    rds_endpoint    = module.rds.db_instance_endpoint
    redis_endpoint  = module.redis.cluster_cache_nodes[0].address
    s3_files_bucket = aws_s3_bucket.app_files.bucket
  }
  sensitive = true
}
