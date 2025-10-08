# IA2GOOD Platform - Terraform Infrastructure

This directory contains Terraform configuration for deploying the IA2GOOD platform infrastructure on AWS.

## 📋 Overview

The Terraform configuration provisions:
- **VPC** with public and private subnets across 3 availability zones
- **EKS Cluster** (Kubernetes) with auto-scaling node groups
- **RDS PostgreSQL** with PostGIS extension for geospatial data
- **ElastiCache Redis** for caching and session management
- **S3 Buckets** for file storage and backups
- **Security Groups** and network isolation
- **CloudWatch** log groups and monitoring

## 🚀 Prerequisites

1. **AWS CLI** configured with appropriate credentials
2. **Terraform** v1.5+ installed
3. **kubectl** for Kubernetes management
4. **Appropriate IAM permissions** for resource creation

## 📦 Installation

### 1. Initialize Terraform

```bash
cd infrastructure/terraform
terraform init
```

### 2. Create a terraform.tfvars file

```bash
cat > terraform.tfvars <<EOL
project_name = "ia2good"
environment  = "production"
aws_region   = "eu-west-1"
owner_email  = "admin@ia2good.com"

# Adjust based on your needs
node_group_min_size     = 2
node_group_max_size     = 10
node_group_desired_size = 3

db_instance_class = "db.t3.medium"
redis_node_type   = "cache.t3.medium"
EOL
```

### 3. Plan the infrastructure

```bash
terraform plan
```

### 4. Deploy the infrastructure

```bash
terraform apply
```

## 🔧 Configuration

### Environment-Specific Variables

Create separate `.tfvars` files for each environment:

**development.tfvars**
```hcl
environment             = "development"
node_group_desired_size = 2
db_instance_class       = "db.t3.small"
redis_node_type         = "cache.t3.small"
enable_multi_az         = false
```

**production.tfvars**
```hcl
environment             = "production"
node_group_desired_size = 5
db_instance_class       = "db.r5.xlarge"
redis_node_type         = "cache.r5.large"
enable_multi_az         = true
```

Deploy specific environment:
```bash
terraform apply -var-file="production.tfvars"
```

## 📊 Outputs

After deployment, Terraform provides important connection information:

```bash
# View all outputs
terraform output

# Get specific output
terraform output eks_cluster_endpoint
terraform output rds_endpoint

# Configure kubectl
$(terraform output -raw kubectl_config_command)
```

## 🔐 Security Best Practices

1. **Remote State**: Store Terraform state in S3 with encryption and DynamoDB locking
2. **Secrets Management**: Use AWS Secrets Manager or Parameter Store for sensitive data
3. **IAM Roles**: Use least privilege principle for all IAM policies
4. **Encryption**: Enable encryption at rest for all data stores
5. **Network Security**: Use private subnets for databases and application workloads

## 🛠️ Common Operations

### Update Infrastructure

```bash
# Make changes to .tf files
terraform plan
terraform apply
```

### Scaling

```bash
# Update node group size
terraform apply -var="node_group_desired_size=5"
```

### Destroy Infrastructure

```bash
# ⚠️ Warning: This will delete all resources!
terraform destroy
```

## 📝 Module Structure

```
terraform/
├── main.tf           # Main infrastructure configuration
├── variables.tf      # Input variables
├── outputs.tf        # Output values
├── versions.tf       # Provider versions (optional)
└── README.md         # This file
```

## 🔄 CI/CD Integration

### GitHub Actions Example

```yaml
name: Terraform Deploy
on:
  push:
    branches: [main]
    paths:
      - 'infrastructure/terraform/**'

jobs:
  terraform:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: hashicorp/setup-terraform@v2
      
      - name: Terraform Init
        run: terraform init
        working-directory: infrastructure/terraform
      
      - name: Terraform Plan
        run: terraform plan
        working-directory: infrastructure/terraform
      
      - name: Terraform Apply
        if: github.ref == 'refs/heads/main'
        run: terraform apply -auto-approve
        working-directory: infrastructure/terraform
        env:
          AWS_ACCESS_KEY_ID: ${{ secrets.AWS_ACCESS_KEY_ID }}
          AWS_SECRET_ACCESS_KEY: ${{ secrets.AWS_SECRET_ACCESS_KEY }}
```

## 💰 Cost Estimation

Use Terraform Cost Estimation tools:

```bash
# Using Infracost
infracost breakdown --path .

# Estimated monthly costs (production):
# - EKS Cluster: ~$70/month
# - EC2 Nodes (3x t3.large): ~$150/month
# - RDS (db.t3.medium): ~$60/month
# - ElastiCache (cache.t3.medium): ~$50/month
# - Data Transfer & Storage: ~$50/month
# Total: ~$380/month (approximate)
```

## 🐛 Troubleshooting

### Issue: Terraform state lock

```bash
# Force unlock (use carefully!)
terraform force-unlock LOCK_ID
```

### Issue: EKS cluster access denied

```bash
# Update kubeconfig
aws eks update-kubeconfig --region eu-west-1 --name ia2good-eks-production

# Verify access
kubectl get nodes
```

### Issue: RDS connection timeout

- Check security group rules
- Verify VPC configuration
- Ensure application is in the same VPC/subnet

## 📚 Additional Resources

- [Terraform AWS Provider](https://registry.terraform.io/providers/hashicorp/aws/latest/docs)
- [AWS EKS Best Practices](https://aws.github.io/aws-eks-best-practices/)
- [Terraform Best Practices](https://www.terraform-best-practices.com/)

## 🤝 Support

For infrastructure issues, contact: infrastructure@ia2good.com
