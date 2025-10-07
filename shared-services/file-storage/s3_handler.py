"""S3/MinIO handler for file storage"""

import os
import boto3
from botocore.exceptions import ClientError
from typing import Optional, BinaryIO
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)

# S3/MinIO configuration
S3_ENDPOINT = os.getenv("S3_ENDPOINT", "http://localhost:9000")
S3_ACCESS_KEY = os.getenv("S3_ACCESS_KEY", "minioadmin")
S3_SECRET_KEY = os.getenv("S3_SECRET_KEY", "minioadmin")
S3_BUCKET_NAME = os.getenv("S3_BUCKET_NAME", "ia2good-files")
S3_REGION = os.getenv("S3_REGION", "eu-west-1")


class S3Handler:
    """Handler for S3/MinIO operations"""
    
    def __init__(self):
        """Initialize S3 client"""
        self.client = boto3.client(
            's3',
            endpoint_url=S3_ENDPOINT if "localhost" in S3_ENDPOINT or "127.0.0.1" in S3_ENDPOINT else None,
            aws_access_key_id=S3_ACCESS_KEY,
            aws_secret_access_key=S3_SECRET_KEY,
            region_name=S3_REGION
        )
        self.bucket_name = S3_BUCKET_NAME
        self._ensure_bucket_exists()
    
    def _ensure_bucket_exists(self):
        """Create bucket if it doesn't exist"""
        try:
            self.client.head_bucket(Bucket=self.bucket_name)
            logger.info(f"Bucket {self.bucket_name} exists")
        except ClientError:
            try:
                self.client.create_bucket(Bucket=self.bucket_name)
                logger.info(f"Created bucket {self.bucket_name}")
            except ClientError as e:
                logger.error(f"Error creating bucket: {e}")
    
    def upload_file(self, file_obj: BinaryIO, key: str, content_type: str = None) -> dict:
        """
        Upload file to S3/MinIO
        
        Args:
            file_obj: File object to upload
            key: S3 key (file path)
            content_type: MIME type of the file
            
        Returns:
            Dictionary with upload result
        """
        try:
            extra_args = {}
            if content_type:
                extra_args['ContentType'] = content_type
            
            self.client.upload_fileobj(
                file_obj,
                self.bucket_name,
                key,
                ExtraArgs=extra_args
            )
            
            url = self.get_file_url(key)
            
            logger.info(f"Uploaded file to {key}")
            
            return {
                "success": True,
                "key": key,
                "url": url,
                "bucket": self.bucket_name
            }
        except ClientError as e:
            logger.error(f"Error uploading file: {e}")
            return {
                "success": False,
                "error": str(e)
            }
    
    def download_file(self, key: str, file_obj: BinaryIO) -> bool:
        """
        Download file from S3/MinIO
        
        Args:
            key: S3 key (file path)
            file_obj: File object to write to
            
        Returns:
            True if successful, False otherwise
        """
        try:
            self.client.download_fileobj(self.bucket_name, key, file_obj)
            logger.info(f"Downloaded file from {key}")
            return True
        except ClientError as e:
            logger.error(f"Error downloading file: {e}")
            return False
    
    def delete_file(self, key: str) -> bool:
        """
        Delete file from S3/MinIO
        
        Args:
            key: S3 key (file path)
            
        Returns:
            True if successful, False otherwise
        """
        try:
            self.client.delete_object(Bucket=self.bucket_name, Key=key)
            logger.info(f"Deleted file {key}")
            return True
        except ClientError as e:
            logger.error(f"Error deleting file: {e}")
            return False
    
    def get_file_url(self, key: str, expires_in: int = 3600) -> str:
        """
        Generate presigned URL for file access
        
        Args:
            key: S3 key (file path)
            expires_in: URL expiration time in seconds
            
        Returns:
            Presigned URL
        """
        try:
            url = self.client.generate_presigned_url(
                'get_object',
                Params={'Bucket': self.bucket_name, 'Key': key},
                ExpiresIn=expires_in
            )
            return url
        except ClientError as e:
            logger.error(f"Error generating presigned URL: {e}")
            return ""
    
    def list_files(self, prefix: str = "") -> list:
        """
        List files in bucket with optional prefix
        
        Args:
            prefix: Optional prefix to filter files
            
        Returns:
            List of file keys
        """
        try:
            response = self.client.list_objects_v2(
                Bucket=self.bucket_name,
                Prefix=prefix
            )
            
            if 'Contents' not in response:
                return []
            
            return [obj['Key'] for obj in response['Contents']]
        except ClientError as e:
            logger.error(f"Error listing files: {e}")
            return []
    
    def file_exists(self, key: str) -> bool:
        """
        Check if file exists in S3/MinIO
        
        Args:
            key: S3 key (file path)
            
        Returns:
            True if file exists, False otherwise
        """
        try:
            self.client.head_object(Bucket=self.bucket_name, Key=key)
            return True
        except ClientError:
            return False


# Global S3 handler instance
s3_handler = S3Handler()

# Convenience functions
async def upload_file(file_obj: BinaryIO, key: str, content_type: str = None) -> dict:
    """Upload file to S3/MinIO"""
    return s3_handler.upload_file(file_obj, key, content_type)


async def download_file(key: str, file_obj: BinaryIO) -> bool:
    """Download file from S3/MinIO"""
    return s3_handler.download_file(key, file_obj)


async def delete_file(key: str) -> bool:
    """Delete file from S3/MinIO"""
    return s3_handler.delete_file(key)
