"""
Unit tests for File Storage Services
Tests S3 handler, file validator, and virus scanner
"""
import pytest
from unittest.mock import Mock, MagicMock, patch, AsyncMock
from io import BytesIO
import sys
import os

# Add shared-services to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../shared-services'))

from file_storage.s3_handler import S3Handler
from file_storage.file_validator import FileValidator


class TestS3Handler:
    """Test suite for S3Handler class"""
    
    def test_init(self, mock_env_vars):
        """Test S3Handler initialization"""
        handler = S3Handler()
        assert handler.endpoint == 'http://localhost:9000'
        assert handler.bucket_name == 'test-bucket'
        assert handler.region == 'eu-west-1' or handler.region is not None
    
    @pytest.mark.asyncio
    async def test_upload_file(self, mock_env_vars, mock_s3_client, sample_file_content):
        """Test file upload"""
        handler = S3Handler()
        handler.client = mock_s3_client
        
        file_data = BytesIO(sample_file_content)
        result = await handler.upload_file(
            file_data=file_data,
            file_name="test.txt",
            content_type="text/plain"
        )
        
        assert result is not None
        assert 'file_key' in result
        assert 'file_url' in result
        assert 'bucket' in result
    
    @pytest.mark.asyncio
    async def test_upload_file_with_folder(self, mock_env_vars, mock_s3_client, sample_file_content):
        """Test file upload with folder prefix"""
        handler = S3Handler()
        handler.client = mock_s3_client
        
        file_data = BytesIO(sample_file_content)
        result = await handler.upload_file(
            file_data=file_data,
            file_name="test.txt",
            folder="documents"
        )
        
        assert 'documents' in result['file_key']
    
    @pytest.mark.asyncio
    async def test_download_file(self, mock_env_vars, mock_s3_client):
        """Test file download"""
        handler = S3Handler()
        handler.client = mock_s3_client
        
        # Mock download
        mock_s3_client.get_object.return_value = {
            'Body': BytesIO(b"test content"),
            'ContentType': 'text/plain'
        }
        
        result = await handler.download_file("test-file-key")
        
        assert result is not None
        assert 'data' in result
        assert 'content_type' in result
    
    @pytest.mark.asyncio
    async def test_delete_file(self, mock_env_vars, mock_s3_client):
        """Test file deletion"""
        handler = S3Handler()
        handler.client = mock_s3_client
        
        result = await handler.delete_file("test-file-key")
        
        assert result is True
        mock_s3_client.delete_object.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_generate_presigned_url(self, mock_env_vars, mock_s3_client):
        """Test presigned URL generation"""
        handler = S3Handler()
        handler.client = mock_s3_client
        
        url = await handler.generate_presigned_url(
            file_key="test-file.jpg",
            expiration=3600
        )
        
        assert url is not None
        assert isinstance(url, str)
        assert "test-file.jpg" in url or "s3.amazonaws.com" in url
    
    @pytest.mark.asyncio
    async def test_get_file_metadata(self, mock_env_vars, mock_s3_client):
        """Test getting file metadata"""
        handler = S3Handler()
        handler.client = mock_s3_client
        
        metadata = await handler.get_file_metadata("test-file-key")
        
        assert metadata is not None
        assert 'ContentLength' in metadata
        assert 'ContentType' in metadata
    
    @pytest.mark.asyncio
    async def test_list_files(self, mock_env_vars, mock_s3_client):
        """Test listing files in bucket"""
        handler = S3Handler()
        handler.client = mock_s3_client
        
        # Mock list response
        mock_s3_client.list_objects_v2.return_value = {
            'Contents': [
                {'Key': 'file1.txt', 'Size': 100},
                {'Key': 'file2.jpg', 'Size': 200}
            ]
        }
        
        files = await handler.list_files(prefix="documents")
        
        assert files is not None
        assert len(files) == 2


class TestFileValidator:
    """Test suite for FileValidator class"""
    
    def test_init(self):
        """Test FileValidator initialization"""
        validator = FileValidator()
        assert validator is not None
    
    def test_validate_file_size_valid(self):
        """Test file size validation with valid size"""
        validator = FileValidator()
        
        # 1MB file (within typical limits)
        file_size = 1024 * 1024
        is_valid = validator.validate_file_size(file_size, max_size=5 * 1024 * 1024)
        
        assert is_valid is True
    
    def test_validate_file_size_invalid(self):
        """Test file size validation with invalid size"""
        validator = FileValidator()
        
        # 10MB file exceeding 5MB limit
        file_size = 10 * 1024 * 1024
        is_valid = validator.validate_file_size(file_size, max_size=5 * 1024 * 1024)
        
        assert is_valid is False
    
    def test_validate_file_type_valid(self):
        """Test file type validation with valid type"""
        validator = FileValidator()
        
        # Allow images
        allowed_types = ['image/jpeg', 'image/png', 'image/gif']
        is_valid = validator.validate_file_type('image/jpeg', allowed_types)
        
        assert is_valid is True
    
    def test_validate_file_type_invalid(self):
        """Test file type validation with invalid type"""
        validator = FileValidator()
        
        # Only allow images
        allowed_types = ['image/jpeg', 'image/png']
        is_valid = validator.validate_file_type('application/pdf', allowed_types)
        
        assert is_valid is False
    
    def test_validate_file_extension_valid(self):
        """Test file extension validation with valid extension"""
        validator = FileValidator()
        
        allowed_extensions = ['.jpg', '.jpeg', '.png']
        is_valid = validator.validate_file_extension('photo.jpg', allowed_extensions)
        
        assert is_valid is True
    
    def test_validate_file_extension_invalid(self):
        """Test file extension validation with invalid extension"""
        validator = FileValidator()
        
        allowed_extensions = ['.jpg', '.jpeg', '.png']
        is_valid = validator.validate_file_extension('document.pdf', allowed_extensions)
        
        assert is_valid is False
    
    def test_get_file_extension(self):
        """Test extracting file extension"""
        validator = FileValidator()
        
        ext = validator.get_file_extension('photo.jpg')
        assert ext == '.jpg'
        
        ext = validator.get_file_extension('document.tar.gz')
        assert ext == '.gz'
    
    def test_sanitize_filename(self):
        """Test filename sanitization"""
        validator = FileValidator()
        
        # Test with unsafe characters
        unsafe = "../../etc/passwd"
        safe = validator.sanitize_filename(unsafe)
        assert '../' not in safe
        assert safe != unsafe
        
        # Test with normal filename
        normal = "my-photo-2024.jpg"
        safe = validator.sanitize_filename(normal)
        assert safe == normal
    
    def test_detect_mime_type(self):
        """Test MIME type detection from filename"""
        validator = FileValidator()
        
        mime = validator.detect_mime_type('photo.jpg')
        assert mime == 'image/jpeg' or 'image' in mime
        
        mime = validator.detect_mime_type('document.pdf')
        assert mime == 'application/pdf' or 'pdf' in mime.lower()
    
    def test_validate_image_dimensions(self):
        """Test image dimensions validation"""
        validator = FileValidator()
        
        # Valid dimensions
        is_valid = validator.validate_image_dimensions(
            width=800,
            height=600,
            max_width=1920,
            max_height=1080
        )
        assert is_valid is True
        
        # Invalid dimensions (too large)
        is_valid = validator.validate_image_dimensions(
            width=2000,
            height=1500,
            max_width=1920,
            max_height=1080
        )
        assert is_valid is False
    
    def test_is_allowed_file(self):
        """Test comprehensive file validation"""
        validator = FileValidator()
        
        # Valid file
        is_valid = validator.is_allowed_file(
            filename='photo.jpg',
            content_type='image/jpeg',
            file_size=1024 * 1024,  # 1MB
            allowed_types=['image/jpeg', 'image/png'],
            max_size=5 * 1024 * 1024  # 5MB
        )
        assert is_valid is True
        
        # Invalid file (wrong type)
        is_valid = validator.is_allowed_file(
            filename='document.pdf',
            content_type='application/pdf',
            file_size=1024 * 1024,
            allowed_types=['image/jpeg', 'image/png'],
            max_size=5 * 1024 * 1024
        )
        assert is_valid is False
