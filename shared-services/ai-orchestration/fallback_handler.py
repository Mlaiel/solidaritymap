"""Fallback handler for AI service failures"""

import logging
from typing import Dict, Any, Optional, List, Callable
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class FallbackHandler:
    """Handle fallbacks when AI services fail"""
    
    def __init__(self):
        """Initialize fallback handler"""
        self.fallback_chain: List[str] = ["openai", "anthropic", "google", "local"]
        self.failure_counts: Dict[str, int] = {}
        self.last_failure: Dict[str, datetime] = {}
        self.max_retries = 3
        self.backoff_time = 300  # 5 minutes
    
    def record_failure(self, provider: str):
        """
        Record a provider failure
        
        Args:
            provider: Provider name that failed
        """
        if provider not in self.failure_counts:
            self.failure_counts[provider] = 0
        
        self.failure_counts[provider] += 1
        self.last_failure[provider] = datetime.now()
        
        logger.warning(f"Provider {provider} failed (count: {self.failure_counts[provider]})")
    
    def record_success(self, provider: str):
        """
        Record a provider success (reset failure count)
        
        Args:
            provider: Provider name that succeeded
        """
        if provider in self.failure_counts:
            self.failure_counts[provider] = 0
        
        logger.info(f"Provider {provider} succeeded, reset failure count")
    
    def is_available(self, provider: str) -> bool:
        """
        Check if provider is available (not in backoff)
        
        Args:
            provider: Provider name
            
        Returns:
            True if available, False if in backoff
        """
        if provider not in self.last_failure:
            return True
        
        # Check if backoff period has passed
        backoff_until = self.last_failure[provider] + timedelta(seconds=self.backoff_time)
        
        if datetime.now() > backoff_until:
            # Reset failure count after backoff
            self.failure_counts[provider] = 0
            return True
        
        failure_count = self.failure_counts.get(provider, 0)
        
        if failure_count >= self.max_retries:
            logger.warning(f"Provider {provider} in backoff until {backoff_until}")
            return False
        
        return True
    
    def get_next_provider(self, current_provider: str) -> Optional[str]:
        """
        Get next provider in fallback chain
        
        Args:
            current_provider: Current provider that failed
            
        Returns:
            Next provider to try or None
        """
        try:
            current_index = self.fallback_chain.index(current_provider)
        except ValueError:
            current_index = -1
        
        # Try remaining providers in chain
        for i in range(current_index + 1, len(self.fallback_chain)):
            provider = self.fallback_chain[i]
            if self.is_available(provider):
                logger.info(f"Falling back to provider: {provider}")
                return provider
        
        # No available fallback
        logger.error("No available fallback providers")
        return None
    
    async def execute_with_fallback(
        self,
        primary_provider: str,
        execute_func: Callable,
        *args,
        **kwargs
    ) -> Dict[str, Any]:
        """
        Execute request with automatic fallback
        
        Args:
            primary_provider: Primary provider to try first
            execute_func: Async function to execute
            *args: Positional arguments for execute_func
            **kwargs: Keyword arguments for execute_func
            
        Returns:
            Response from successful provider
            
        Raises:
            Exception: If all providers fail
        """
        current_provider = primary_provider
        last_error = None
        
        while current_provider:
            try:
                # Try current provider
                logger.info(f"Trying provider: {current_provider}")
                result = await execute_func(provider=current_provider, *args, **kwargs)
                
                # Success!
                self.record_success(current_provider)
                result["fallback_used"] = current_provider != primary_provider
                result["provider_used"] = current_provider
                
                return result
                
            except Exception as e:
                logger.error(f"Provider {current_provider} failed: {e}")
                self.record_failure(current_provider)
                last_error = e
                
                # Try next provider
                current_provider = self.get_next_provider(current_provider)
        
        # All providers failed
        error_msg = f"All AI providers failed. Last error: {last_error}"
        logger.error(error_msg)
        
        return {
            "success": False,
            "error": error_msg,
            "fallback_exhausted": True
        }
    
    def get_status(self) -> Dict[str, Any]:
        """
        Get fallback handler status
        
        Returns:
            Dictionary with status information
        """
        available_providers = [
            p for p in self.fallback_chain if self.is_available(p)
        ]
        
        return {
            "fallback_chain": self.fallback_chain,
            "available_providers": available_providers,
            "failure_counts": self.failure_counts,
            "max_retries": self.max_retries,
            "backoff_time": self.backoff_time
        }
    
    def reset(self):
        """Reset all failure tracking"""
        self.failure_counts.clear()
        self.last_failure.clear()
        logger.info("Reset fallback handler")


# Global fallback handler instance
fallback_handler = FallbackHandler()
