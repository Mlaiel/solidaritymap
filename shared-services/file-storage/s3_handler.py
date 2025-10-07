"""
S3/MinIO file storage handler.
"""
from minio import Minio
from minio.error import S3Error
import os
from typing import Optional, BinaryIO
from datetime import timedelta
from dotenv import load_dotenv

load_dotenv()

S3_ENDPOINT = os.getenv("S3_ENDPOINT", "localhost:9000").replace("http://", "").replace("https://", "")
S3_ACCESS_KEY = os.getenv("S3_ACCESS_KEY", "minioadmin")
S3_SECRET_KEY = os.getenv("S3_SECRET_KEY", "minioadmin")
S3_BUCKET_NAME = os.getenv("S3_BUCKET_NAME", "ia2good-files")
S3_USE_SSL = os.getenv("S3_USE_SSL", "false").lower() == "true"


class S3Handler:
    """Handler for S3/MinIO file storage operations."""
    
    def __init__(self):
        self.client = Minio(
            S3_ENDPOINT,
            access_key=S3_ACCESS_KEY,
            secret_key=S3_SECRET_KEY,
            secure=S3_USE_SSL
        )
        self.bucket_name = S3_BUCKET_NAME
        self._ensure_bucket_exists()
    
    def _ensure_bucket_exists(self):
        """Create bucket if it doesn't exist."""
        try:
            if not self.client.bucket_exists(self.bucket_name):
                self.client.make_bucket(self.bucket_name)
                print(f"Created bucket: {self.bucket_name}")
        except S3Error as e:
            print(f"Error checking/creating bucket: {e}")
    
    def upload_file(
        self,
        file_path: str,
        object_name: str,
        content_type: Optional[str] = None
    ) -> bool:
        """
        Upload a file to S3.
        
        Args:
            file_path: Local file path
            object_name: Object name in S3
            content_type: MIME type
            
        Returns:
            True if uploaded successfully
        """
        try:
            self.client.fput_object(
                self.bucket_name,
                object_name,
                file_path,
                content_type=content_type
            )
            return True
        except S3Error as e:
            print(f"Error uploading file: {e}")
            return False
    
    def upload_file_object(
        self,
        file_data: BinaryIO,
        object_name: str,
        file_size: int,
        content_type: Optional[str] = None
    ) -> bool:
        """
        Upload a file object to S3.
        
        Args:
            file_data: File-like object
            object_name: Object name in S3
            file_size: Size of file in bytes
            content_type: MIME type
            
        Returns:
            True if uploaded successfully
        """
        try:
            self.client.put_object(
                self.bucket_name,
                object_name,
                file_data,
                file_size,
                content_type=content_type
            )
            return True
        except S3Error as e:
            print(f"Error uploading file object: {e}")
            return False
    
    def download_file(self, object_name: str, file_path: str) -> bool:
        """
        Download a file from S3.
        
        Args:
            object_name: Object name in S3
            file_path: Local file path to save to
            
        Returns:
            True if downloaded successfully
        """
        try:
            self.client.fget_object(
                self.bucket_name,
                object_name,
                file_path
            )
            return True
        except S3Error as e:
            print(f"Error downloading file: {e}")
            return False
    
    def get_file_object(self, object_name: str):
        """
        Get a file object from S3.
        
        Args:
            object_name: Object name in S3
            
        Returns:
            HTTPResponse object or None
        """
        try:
            return self.client.get_object(self.bucket_name, object_name)
        except S3Error as e:
            print(f"Error getting file object: {e}")
            return None
    
    def delete_file(self, object_name: str) -> bool:
        """
        Delete a file from S3.
        
        Args:
            object_name: Object name in S3
            
        Returns:
            True if deleted successfully
        """
        try:
            self.client.remove_object(self.bucket_name, object_name)
            return True
        except S3Error as e:
            print(f"Error deleting file: {e}")
            return False
    
    def file_exists(self, object_name: str) -> bool:
        """
        Check if a file exists in S3.
        
        Args:
            object_name: Object name in S3
            
        Returns:
            True if file exists
        """
        try:
            self.client.stat_object(self.bucket_name, object_name)
            return True
        except S3Error:
            return False
    
    def get_presigned_url(
        self,
        object_name: str,
        expires: timedelta = timedelta(hours=1)
    ) -> Optional[str]:
        """
        Generate a presigned URL for temporary file access.
        
        Args:
            object_name: Object name in S3
            expires: Expiration time
            
        Returns:
            Presigned URL or None
        """
        try:
            return self.client.presigned_get_object(
                self.bucket_name,
                object_name,
                expires=expires
            )
        except S3Error as e:
            print(f"Error generating presigned URL: {e}")
            return None


# Singleton instance
s3_handler = S3Handler()
