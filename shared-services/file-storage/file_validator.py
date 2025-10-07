"""File validation utilities"""

import os
import magic
from typing import Optional, List
import logging

logger = logging.getLogger(__name__)

# Allowed file types and sizes
ALLOWED_IMAGE_TYPES = ['image/jpeg', 'image/png', 'image/gif', 'image/webp']
ALLOWED_DOCUMENT_TYPES = ['application/pdf', 'application/msword', 
                          'application/vnd.openxmlformats-officedocument.wordprocessingml.document']
ALLOWED_VIDEO_TYPES = ['video/mp4', 'video/mpeg', 'video/quicktime', 'video/webm']
ALLOWED_AUDIO_TYPES = ['audio/mpeg', 'audio/wav', 'audio/ogg', 'audio/webm']

# Maximum file sizes (in bytes)
MAX_IMAGE_SIZE = 10 * 1024 * 1024  # 10 MB
MAX_DOCUMENT_SIZE = 20 * 1024 * 1024  # 20 MB
MAX_VIDEO_SIZE = 100 * 1024 * 1024  # 100 MB
MAX_AUDIO_SIZE = 50 * 1024 * 1024  # 50 MB


class FileValidationError(Exception):
    """Exception raised for file validation errors"""
    pass


def validate_file(
    file_content: bytes,
    file_name: str,
    allowed_types: Optional[List[str]] = None,
    max_size: Optional[int] = None
) -> dict:
    """
    Validate file content and metadata
    
    Args:
        file_content: File content bytes
        file_name: Original file name
        allowed_types: List of allowed MIME types
        max_size: Maximum file size in bytes
        
    Returns:
        Dictionary with validation results
        
    Raises:
        FileValidationError: If validation fails
    """
    # Check file size
    file_size = len(file_content)
    
    if max_size and file_size > max_size:
        raise FileValidationError(f"File size {file_size} exceeds maximum {max_size}")
    
    # Detect MIME type
    try:
        mime_type = magic.from_buffer(file_content, mime=True)
    except Exception as e:
        logger.warning(f"Could not detect MIME type: {e}, using file extension")
        mime_type = _guess_mime_type_from_extension(file_name)
    
    # Validate MIME type
    if allowed_types and mime_type not in allowed_types:
        raise FileValidationError(f"File type {mime_type} not allowed")
    
    # Check for dangerous file extensions
    dangerous_extensions = ['.exe', '.bat', '.cmd', '.sh', '.ps1', '.app', '.jar']
    file_ext = os.path.splitext(file_name)[1].lower()
    
    if file_ext in dangerous_extensions:
        raise FileValidationError(f"Dangerous file extension: {file_ext}")
    
    return {
        "valid": True,
        "mime_type": mime_type,
        "size": file_size,
        "file_name": file_name,
        "extension": file_ext
    }


def _guess_mime_type_from_extension(file_name: str) -> str:
    """
    Guess MIME type from file extension
    
    Args:
        file_name: File name with extension
        
    Returns:
        Guessed MIME type
    """
    ext_map = {
        '.jpg': 'image/jpeg',
        '.jpeg': 'image/jpeg',
        '.png': 'image/png',
        '.gif': 'image/gif',
        '.pdf': 'application/pdf',
        '.doc': 'application/msword',
        '.docx': 'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
        '.mp4': 'video/mp4',
        '.mp3': 'audio/mpeg',
        '.wav': 'audio/wav'
    }
    
    file_ext = os.path.splitext(file_name)[1].lower()
    return ext_map.get(file_ext, 'application/octet-stream')


def validate_image(file_content: bytes, file_name: str) -> dict:
    """
    Validate image file
    
    Args:
        file_content: Image file content
        file_name: Original file name
        
    Returns:
        Dictionary with validation results
    """
    return validate_file(
        file_content,
        file_name,
        allowed_types=ALLOWED_IMAGE_TYPES,
        max_size=MAX_IMAGE_SIZE
    )


def validate_document(file_content: bytes, file_name: str) -> dict:
    """
    Validate document file
    
    Args:
        file_content: Document file content
        file_name: Original file name
        
    Returns:
        Dictionary with validation results
    """
    return validate_file(
        file_content,
        file_name,
        allowed_types=ALLOWED_DOCUMENT_TYPES,
        max_size=MAX_DOCUMENT_SIZE
    )


def validate_video(file_content: bytes, file_name: str) -> dict:
    """
    Validate video file
    
    Args:
        file_content: Video file content
        file_name: Original file name
        
    Returns:
        Dictionary with validation results
    """
    return validate_file(
        file_content,
        file_name,
        allowed_types=ALLOWED_VIDEO_TYPES,
        max_size=MAX_VIDEO_SIZE
    )


def validate_audio(file_content: bytes, file_name: str) -> dict:
    """
    Validate audio file
    
    Args:
        file_content: Audio file content
        file_name: Original file name
        
    Returns:
        Dictionary with validation results
    """
    return validate_file(
        file_content,
        file_name,
        allowed_types=ALLOWED_AUDIO_TYPES,
        max_size=MAX_AUDIO_SIZE
    )
