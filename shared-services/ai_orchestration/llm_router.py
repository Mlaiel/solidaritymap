"""
LLM Router for managing multiple AI providers.
"""
from typing import Optional, Dict, Any, List
from enum import Enum
import os
from dotenv import load_dotenv

load_dotenv()


class LLMProvider(str, Enum):
    """Supported LLM providers."""
    OPENAI = "openai"
    ANTHROPIC = "anthropic"
    GOOGLE = "google"


class LLMRouter:
    """Router for orchestrating multiple LLM providers."""
    
    def __init__(self):
        self.providers = {
            LLMProvider.OPENAI: os.getenv("OPENAI_API_KEY"),
            LLMProvider.ANTHROPIC: os.getenv("ANTHROPIC_API_KEY"),
            LLMProvider.GOOGLE: os.getenv("GOOGLE_AI_API_KEY"),
        }
        self.default_provider = LLMProvider.OPENAI
        self.fallback_order = [
            LLMProvider.OPENAI,
            LLMProvider.ANTHROPIC,
            LLMProvider.GOOGLE
        ]
    
    def is_provider_available(self, provider: LLMProvider) -> bool:
        """
        Check if a provider is configured and available.
        
        Args:
            provider: LLM provider to check
            
        Returns:
            True if provider is available
        """
        return self.providers.get(provider) is not None
    
    def get_available_providers(self) -> List[LLMProvider]:
        """
        Get list of available providers.
        
        Returns:
            List of available providers
        """
        return [
            provider for provider in self.providers
            if self.is_provider_available(provider)
        ]
    
    async def generate_completion(
        self,
        prompt: str,
        provider: Optional[LLMProvider] = None,
        max_tokens: int = 1000,
        temperature: float = 0.7,
        **kwargs
    ) -> Dict[str, Any]:
        """
        Generate text completion using specified or default provider.
        
        Args:
            prompt: Input prompt
            provider: LLM provider to use (optional)
            max_tokens: Maximum tokens to generate
            temperature: Sampling temperature
            **kwargs: Additional provider-specific parameters
            
        Returns:
            Dict with response and metadata
        """
        provider = provider or self.default_provider
        
        # Try primary provider
        try:
            return await self._call_provider(
                provider, prompt, max_tokens, temperature, **kwargs
            )
        except Exception as e:
            print(f"Error with {provider}: {e}")
            
            # Try fallback providers
            for fallback_provider in self.fallback_order:
                if fallback_provider != provider and self.is_provider_available(fallback_provider):
                    try:
                        return await self._call_provider(
                            fallback_provider, prompt, max_tokens, temperature, **kwargs
                        )
                    except Exception as fe:
                        print(f"Fallback error with {fallback_provider}: {fe}")
                        continue
            
            # All providers failed
            raise Exception("All LLM providers failed")
    
    async def _call_provider(
        self,
        provider: LLMProvider,
        prompt: str,
        max_tokens: int,
        temperature: float,
        **kwargs
    ) -> Dict[str, Any]:
        """
        Call specific provider.
        
        Args:
            provider: LLM provider
            prompt: Input prompt
            max_tokens: Maximum tokens
            temperature: Temperature
            **kwargs: Additional parameters
            
        Returns:
            Response dict
        """
        if provider == LLMProvider.OPENAI:
            return await self._call_openai(prompt, max_tokens, temperature, **kwargs)
        elif provider == LLMProvider.ANTHROPIC:
            return await self._call_anthropic(prompt, max_tokens, temperature, **kwargs)
        elif provider == LLMProvider.GOOGLE:
            return await self._call_google(prompt, max_tokens, temperature, **kwargs)
        else:
            raise ValueError(f"Unknown provider: {provider}")
    
    async def _call_openai(
        self, prompt: str, max_tokens: int, temperature: float, **kwargs
    ) -> Dict[str, Any]:
        """Call OpenAI API."""
        from openai import AsyncOpenAI
        
        client = AsyncOpenAI(api_key=self.providers[LLMProvider.OPENAI])
        
        response = await client.chat.completions.create(
            model=kwargs.get("model", "gpt-4"),
            messages=[{"role": "user", "content": prompt}],
            max_tokens=max_tokens,
            temperature=temperature
        )
        
        return {
            "text": response.choices[0].message.content,
            "provider": LLMProvider.OPENAI,
            "model": response.model,
            "usage": {
                "prompt_tokens": response.usage.prompt_tokens,
                "completion_tokens": response.usage.completion_tokens,
                "total_tokens": response.usage.total_tokens
            }
        }
    
    async def _call_anthropic(
        self, prompt: str, max_tokens: int, temperature: float, **kwargs
    ) -> Dict[str, Any]:
        """Call Anthropic API."""
        from anthropic import AsyncAnthropic
        
        client = AsyncAnthropic(api_key=self.providers[LLMProvider.ANTHROPIC])
        
        response = await client.messages.create(
            model=kwargs.get("model", "claude-3-5-sonnet-20241022"),
            max_tokens=max_tokens,
            temperature=temperature,
            messages=[{"role": "user", "content": prompt}]
        )
        
        return {
            "text": response.content[0].text,
            "provider": LLMProvider.ANTHROPIC,
            "model": response.model,
            "usage": {
                "prompt_tokens": response.usage.input_tokens,
                "completion_tokens": response.usage.output_tokens,
                "total_tokens": response.usage.input_tokens + response.usage.output_tokens
            }
        }
    
    async def _call_google(
        self, prompt: str, max_tokens: int, temperature: float, **kwargs
    ) -> Dict[str, Any]:
        """Call Google AI API."""
        import google.generativeai as genai
        
        genai.configure(api_key=self.providers[LLMProvider.GOOGLE])
        model = genai.GenerativeModel(kwargs.get("model", "gemini-pro"))
        
        response = await model.generate_content_async(
            prompt,
            generation_config={
                "max_output_tokens": max_tokens,
                "temperature": temperature
            }
        )
        
        return {
            "text": response.text,
            "provider": LLMProvider.GOOGLE,
            "model": "gemini-pro",
            "usage": {
                "prompt_tokens": 0,  # Google doesn't provide token counts easily
                "completion_tokens": 0,
                "total_tokens": 0
            }
        }


# Singleton instance
llm_router = LLMRouter()
