"""Model response caching"""

import os
import hashlib
import json
from typing import Dict, Any, Optional
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)

# Cache configuration
CACHE_ENABLED = os.getenv("AI_CACHE_ENABLED", "true").lower() == "true"
CACHE_TTL = int(os.getenv("AI_CACHE_TTL", "3600"))  # 1 hour default


class ModelCache:
    """Cache for AI model responses"""
    
    def __init__(self):
        """Initialize cache storage"""
        # In production, this would use Redis
        self._cache: Dict[str, Dict[str, Any]] = {}
        self.enabled = CACHE_ENABLED
        self.ttl = CACHE_TTL
    
    def _generate_cache_key(self, prompt: str, model: str, **kwargs) -> str:
        """
        Generate cache key from request parameters
        
        Args:
            prompt: Input prompt
            model: Model name
            **kwargs: Additional parameters
            
        Returns:
            Cache key string
        """
        # Create deterministic key from parameters
        cache_data = {
            "prompt": prompt,
            "model": model,
            **{k: v for k, v in sorted(kwargs.items())}
        }
        
        cache_string = json.dumps(cache_data, sort_keys=True)
        cache_hash = hashlib.sha256(cache_string.encode()).hexdigest()
        
        return f"ai_cache:{model}:{cache_hash}"
    
    def get(self, prompt: str, model: str, **kwargs) -> Optional[Dict[str, Any]]:
        """
        Get cached response
        
        Args:
            prompt: Input prompt
            model: Model name
            **kwargs: Additional parameters
            
        Returns:
            Cached response or None
        """
        if not self.enabled:
            return None
        
        cache_key = self._generate_cache_key(prompt, model, **kwargs)
        
        if cache_key in self._cache:
            cached_item = self._cache[cache_key]
            
            # Check if expired
            if datetime.now() < cached_item["expires_at"]:
                logger.info(f"Cache hit: {cache_key[:32]}...")
                return cached_item["response"]
            else:
                # Remove expired item
                del self._cache[cache_key]
                logger.info(f"Cache expired: {cache_key[:32]}...")
        
        logger.info(f"Cache miss: {cache_key[:32]}...")
        return None
    
    def set(
        self,
        prompt: str,
        model: str,
        response: Dict[str, Any],
        ttl: Optional[int] = None,
        **kwargs
    ):
        """
        Cache a response
        
        Args:
            prompt: Input prompt
            model: Model name
            response: Response to cache
            ttl: Time to live in seconds (optional)
            **kwargs: Additional parameters
        """
        if not self.enabled:
            return
        
        cache_key = self._generate_cache_key(prompt, model, **kwargs)
        ttl = ttl or self.ttl
        
        self._cache[cache_key] = {
            "response": response,
            "cached_at": datetime.now(),
            "expires_at": datetime.now() + timedelta(seconds=ttl)
        }
        
        logger.info(f"Cached response: {cache_key[:32]}... (TTL: {ttl}s)")
    
    def invalidate(self, prompt: str, model: str, **kwargs):
        """
        Invalidate cached response
        
        Args:
            prompt: Input prompt
            model: Model name
            **kwargs: Additional parameters
        """
        cache_key = self._generate_cache_key(prompt, model, **kwargs)
        
        if cache_key in self._cache:
            del self._cache[cache_key]
            logger.info(f"Invalidated cache: {cache_key[:32]}...")
    
    def clear(self):
        """Clear all cached responses"""
        self._cache.clear()
        logger.info("Cleared all AI cache")
    
    def get_stats(self) -> Dict[str, Any]:
        """
        Get cache statistics
        
        Returns:
            Dictionary with cache stats
        """
        total_items = len(self._cache)
        expired_items = 0
        
        now = datetime.now()
        for item in self._cache.values():
            if now >= item["expires_at"]:
                expired_items += 1
        
        return {
            "total_items": total_items,
            "active_items": total_items - expired_items,
            "expired_items": expired_items,
            "enabled": self.enabled,
            "ttl": self.ttl
        }


# Global cache instance
model_cache = ModelCache()


async def cache_response(
    prompt: str,
    model: str,
    response_generator,
    **kwargs
) -> Dict[str, Any]:
    """
    Get cached response or generate new one
    
    Args:
        prompt: Input prompt
        model: Model name
        response_generator: Async function to generate response
        **kwargs: Additional parameters
        
    Returns:
        Response (cached or fresh)
    """
    # Try to get from cache
    cached = model_cache.get(prompt, model, **kwargs)
    if cached:
        return cached
    
    # Generate new response
    response = await response_generator()
    
    # Cache the response
    model_cache.set(prompt, model, response, **kwargs)
    
    return response
