"""
File validation utilities.
"""
import magic
import os
from typing import Optional, List


# Allowed file extensions and MIME types
ALLOWED_IMAGE_EXTENSIONS = ['.jpg', '.jpeg', '.png', '.gif', '.webp', '.svg']
ALLOWED_DOCUMENT_EXTENSIONS = ['.pdf', '.doc', '.docx', '.txt', '.csv', '.xlsx']
ALLOWED_VIDEO_EXTENSIONS = ['.mp4', '.mov', '.avi', '.webm']
ALLOWED_AUDIO_EXTENSIONS = ['.mp3', '.wav', '.ogg', '.m4a']

ALLOWED_IMAGE_MIMES = ['image/jpeg', 'image/png', 'image/gif', 'image/webp', 'image/svg+xml']
ALLOWED_DOCUMENT_MIMES = [
    'application/pdf',
    'application/msword',
    'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
    'text/plain',
    'text/csv',
    'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
]
ALLOWED_VIDEO_MIMES = ['video/mp4', 'video/quicktime', 'video/x-msvideo', 'video/webm']
ALLOWED_AUDIO_MIMES = ['audio/mpeg', 'audio/wav', 'audio/ogg', 'audio/mp4']

# File size limits (in bytes)
MAX_IMAGE_SIZE = 10 * 1024 * 1024  # 10 MB
MAX_DOCUMENT_SIZE = 50 * 1024 * 1024  # 50 MB
MAX_VIDEO_SIZE = 500 * 1024 * 1024  # 500 MB
MAX_AUDIO_SIZE = 50 * 1024 * 1024  # 50 MB


class FileValidator:
    """Validator for uploaded files."""
    
    @staticmethod
    def get_file_extension(filename: str) -> str:
        """Get file extension."""
        return os.path.splitext(filename)[1].lower()
    
    @staticmethod
    def get_mime_type(file_path: str) -> Optional[str]:
        """
        Get MIME type of a file.
        
        Args:
            file_path: Path to file
            
        Returns:
            MIME type string or None
        """
        try:
            mime = magic.Magic(mime=True)
            return mime.from_file(file_path)
        except Exception as e:
            print(f"Error detecting MIME type: {e}")
            return None
    
    @staticmethod
    def get_file_size(file_path: str) -> int:
        """Get file size in bytes."""
        return os.path.getsize(file_path)
    
    @staticmethod
    def is_allowed_extension(filename: str, allowed_extensions: List[str]) -> bool:
        """
        Check if file extension is allowed.
        
        Args:
            filename: File name
            allowed_extensions: List of allowed extensions
            
        Returns:
            True if extension is allowed
        """
        ext = FileValidator.get_file_extension(filename)
        return ext in allowed_extensions
    
    @staticmethod
    def is_allowed_mime(file_path: str, allowed_mimes: List[str]) -> bool:
        """
        Check if MIME type is allowed.
        
        Args:
            file_path: Path to file
            allowed_mimes: List of allowed MIME types
            
        Returns:
            True if MIME type is allowed
        """
        mime = FileValidator.get_mime_type(file_path)
        return mime in allowed_mimes if mime else False
    
    @staticmethod
    def validate_image(file_path: str, filename: str) -> dict:
        """
        Validate an image file.
        
        Args:
            file_path: Path to file
            filename: File name
            
        Returns:
            Dict with validation result
        """
        result = {"valid": True, "errors": []}
        
        # Check extension
        if not FileValidator.is_allowed_extension(filename, ALLOWED_IMAGE_EXTENSIONS):
            result["valid"] = False
            result["errors"].append(f"File extension not allowed. Allowed: {', '.join(ALLOWED_IMAGE_EXTENSIONS)}")
        
        # Check MIME type
        if not FileValidator.is_allowed_mime(file_path, ALLOWED_IMAGE_MIMES):
            result["valid"] = False
            result["errors"].append("File type not allowed")
        
        # Check size
        size = FileValidator.get_file_size(file_path)
        if size > MAX_IMAGE_SIZE:
            result["valid"] = False
            result["errors"].append(f"File too large. Max size: {MAX_IMAGE_SIZE / 1024 / 1024:.1f}MB")
        
        return result
    
    @staticmethod
    def validate_document(file_path: str, filename: str) -> dict:
        """Validate a document file."""
        result = {"valid": True, "errors": []}
        
        if not FileValidator.is_allowed_extension(filename, ALLOWED_DOCUMENT_EXTENSIONS):
            result["valid"] = False
            result["errors"].append(f"File extension not allowed. Allowed: {', '.join(ALLOWED_DOCUMENT_EXTENSIONS)}")
        
        if not FileValidator.is_allowed_mime(file_path, ALLOWED_DOCUMENT_MIMES):
            result["valid"] = False
            result["errors"].append("File type not allowed")
        
        size = FileValidator.get_file_size(file_path)
        if size > MAX_DOCUMENT_SIZE:
            result["valid"] = False
            result["errors"].append(f"File too large. Max size: {MAX_DOCUMENT_SIZE / 1024 / 1024:.1f}MB")
        
        return result
    
    @staticmethod
    def validate_video(file_path: str, filename: str) -> dict:
        """Validate a video file."""
        result = {"valid": True, "errors": []}
        
        if not FileValidator.is_allowed_extension(filename, ALLOWED_VIDEO_EXTENSIONS):
            result["valid"] = False
            result["errors"].append(f"File extension not allowed. Allowed: {', '.join(ALLOWED_VIDEO_EXTENSIONS)}")
        
        if not FileValidator.is_allowed_mime(file_path, ALLOWED_VIDEO_MIMES):
            result["valid"] = False
            result["errors"].append("File type not allowed")
        
        size = FileValidator.get_file_size(file_path)
        if size > MAX_VIDEO_SIZE:
            result["valid"] = False
            result["errors"].append(f"File too large. Max size: {MAX_VIDEO_SIZE / 1024 / 1024:.1f}MB")
        
        return result


# Singleton instance
file_validator = FileValidator()
