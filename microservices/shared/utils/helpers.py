"""Helper utilities"""

from uuid import uuid4
from datetime import datetime
from typing import Optional
from fastapi import Request
import secrets
import string


def generate_unique_id() -> str:
    """
    Generate a unique ID
    
    Returns:
        UUID string
    """
    return str(uuid4())


def generate_random_code(length: int = 6, digits_only: bool = True) -> str:
    """
    Generate a random code
    
    Args:
        length: Length of the code
        digits_only: If True, only use digits, otherwise alphanumeric
        
    Returns:
        Random code string
    """
    if digits_only:
        characters = string.digits
    else:
        characters = string.ascii_uppercase + string.digits
    
    return ''.join(secrets.choice(characters) for _ in range(length))


def get_client_ip(request: Request) -> Optional[str]:
    """
    Get client IP address from request
    
    Args:
        request: FastAPI request object
        
    Returns:
        Client IP address or None
    """
    # Check for forwarded IP (behind proxy/load balancer)
    forwarded = request.headers.get("X-Forwarded-For")
    if forwarded:
        return forwarded.split(",")[0].strip()
    
    # Check for real IP
    real_ip = request.headers.get("X-Real-IP")
    if real_ip:
        return real_ip
    
    # Fall back to client host
    if request.client:
        return request.client.host
    
    return None


def parse_datetime(date_string: str, formats: Optional[list] = None) -> Optional[datetime]:
    """
    Parse datetime string with multiple format attempts
    
    Args:
        date_string: Date string to parse
        formats: List of datetime format strings to try
        
    Returns:
        Datetime object or None if parsing fails
    """
    if formats is None:
        formats = [
            "%Y-%m-%d %H:%M:%S",
            "%Y-%m-%dT%H:%M:%S",
            "%Y-%m-%dT%H:%M:%S.%f",
            "%Y-%m-%dT%H:%M:%SZ",
            "%Y-%m-%d",
            "%d/%m/%Y",
            "%d-%m-%Y",
        ]
    
    for fmt in formats:
        try:
            return datetime.strptime(date_string, fmt)
        except ValueError:
            continue
    
    return None


def format_file_size(size_bytes: int) -> str:
    """
    Format file size in human-readable format
    
    Args:
        size_bytes: File size in bytes
        
    Returns:
        Formatted size string (e.g., "1.5 MB")
    """
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024.0
    
    return f"{size_bytes:.1f} PB"


def truncate_text(text: str, max_length: int = 100, suffix: str = "...") -> str:
    """
    Truncate text to specified length
    
    Args:
        text: Text to truncate
        max_length: Maximum length
        suffix: Suffix to add if truncated
        
    Returns:
        Truncated text
    """
    if len(text) <= max_length:
        return text
    
    return text[:max_length - len(suffix)] + suffix


def slugify(text: str) -> str:
    """
    Convert text to URL-friendly slug
    
    Args:
        text: Text to slugify
        
    Returns:
        Slugified text
    """
    import re
    
    # Convert to lowercase
    text = text.lower()
    
    # Replace spaces and underscores with hyphens
    text = re.sub(r'[\s_]+', '-', text)
    
    # Remove non-alphanumeric characters (except hyphens)
    text = re.sub(r'[^\w\-]', '', text)
    
    # Remove leading/trailing hyphens
    text = text.strip('-')
    
    return text
