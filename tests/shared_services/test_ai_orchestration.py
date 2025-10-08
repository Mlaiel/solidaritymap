"""
Unit tests for AI Orchestration Services
Tests LLM router, model cache, and fallback handler
"""
import pytest
from unittest.mock import Mock, MagicMock, patch, AsyncMock
import sys
import os
from datetime import datetime, timedelta

# Add shared-services to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../shared-services'))

from ai_orchestration.llm_router import LLMRouter
from ai_orchestration.model_cache import ModelCache
from ai_orchestration.fallback_handler import FallbackHandler


class TestLLMRouter:
    """Test suite for LLM Router"""
    
    def test_init(self, mock_env_vars):
        """Test LLMRouter initialization"""
        router = LLMRouter()
        assert router is not None
    
    @pytest.mark.asyncio
    async def test_route_to_best_model(self, mock_env_vars):
        """Test routing request to best available model"""
        router = LLMRouter()
        
        prompt = "What is the capital of France?"
        model = await router.route_request(prompt, task_type="question_answering")
        
        assert model is not None
        assert model in ['gpt-4', 'gpt-3.5-turbo', 'claude-3', 'gemini-pro']
    
    @pytest.mark.asyncio
    async def test_generate_completion(self, mock_env_vars):
        """Test generating completion from LLM"""
        router = LLMRouter()
        
        with patch.object(router, '_call_openai') as mock_call:
            mock_call.return_value = {
                'success': True,
                'response': 'Paris is the capital of France.',
                'model': 'gpt-4',
                'tokens_used': 20
            }
            
            result = await router.generate_completion(
                prompt="What is the capital of France?",
                model="gpt-4"
            )
            
            assert result['success'] is True
            assert 'response' in result
            assert result['model'] == 'gpt-4'
    
    @pytest.mark.asyncio
    async def test_generate_completion_with_fallback(self, mock_env_vars):
        """Test completion with fallback on primary model failure"""
        router = LLMRouter()
        
        # Mock primary model failure and fallback success
        with patch.object(router, '_call_openai') as mock_openai, \
             patch.object(router, '_call_anthropic') as mock_anthropic:
            mock_openai.side_effect = Exception("OpenAI API error")
            mock_anthropic.return_value = {
                'success': True,
                'response': 'Fallback response',
                'model': 'claude-3'
            }
            
            result = await router.generate_completion_with_fallback(
                prompt="Test prompt",
                primary_model="gpt-4",
                fallback_models=["claude-3"]
            )
            
            assert result['success'] is True
            assert result['model'] == 'claude-3'
    
    @pytest.mark.asyncio
    async def test_estimate_tokens(self, mock_env_vars):
        """Test token estimation for prompt"""
        router = LLMRouter()
        
        prompt = "This is a test prompt for token estimation."
        tokens = router.estimate_tokens(prompt)
        
        assert tokens > 0
        assert isinstance(tokens, int)
    
    @pytest.mark.asyncio
    async def test_select_model_by_task(self, mock_env_vars):
        """Test model selection based on task type"""
        router = LLMRouter()
        
        # Different task types
        qa_model = router.select_model_by_task("question_answering")
        code_model = router.select_model_by_task("code_generation")
        analysis_model = router.select_model_by_task("sentiment_analysis")
        
        assert qa_model is not None
        assert code_model is not None
        assert analysis_model is not None
    
    @pytest.mark.asyncio
    async def test_cost_estimation(self, mock_env_vars):
        """Test cost estimation for completion"""
        router = LLMRouter()
        
        cost = router.estimate_cost(
            model="gpt-4",
            input_tokens=100,
            output_tokens=50
        )
        
        assert cost > 0
        assert isinstance(cost, (int, float))


class TestModelCache:
    """Test suite for Model Cache"""
    
    def test_init(self, mock_env_vars, mock_redis):
        """Test ModelCache initialization"""
        cache = ModelCache()
        cache.redis_client = mock_redis
        assert cache is not None
    
    @pytest.mark.asyncio
    async def test_cache_response(self, mock_env_vars, mock_redis):
        """Test caching LLM response"""
        cache = ModelCache()
        cache.redis_client = mock_redis
        
        prompt = "What is 2+2?"
        response = "2+2 equals 4"
        
        await cache.set(prompt, response, ttl=3600)
        
        mock_redis.set.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_get_cached_response(self, mock_env_vars, mock_redis):
        """Test retrieving cached response"""
        cache = ModelCache()
        cache.redis_client = mock_redis
        
        # Mock cached value
        mock_redis.get.return_value = b'{"response": "Cached answer", "timestamp": "2024-01-01T00:00:00"}'
        
        result = await cache.get("What is 2+2?")
        
        assert result is not None
        assert 'response' in result or result == "Cached answer"
    
    @pytest.mark.asyncio
    async def test_cache_miss(self, mock_env_vars, mock_redis):
        """Test cache miss scenario"""
        cache = ModelCache()
        cache.redis_client = mock_redis
        
        mock_redis.get.return_value = None
        
        result = await cache.get("Non-existent prompt")
        
        assert result is None
    
    @pytest.mark.asyncio
    async def test_generate_cache_key(self, mock_env_vars):
        """Test cache key generation"""
        cache = ModelCache()
        
        prompt = "Test prompt"
        model = "gpt-4"
        
        key = cache.generate_cache_key(prompt, model)
        
        assert key is not None
        assert isinstance(key, str)
        assert len(key) > 0
    
    @pytest.mark.asyncio
    async def test_cache_invalidation(self, mock_env_vars, mock_redis):
        """Test cache invalidation"""
        cache = ModelCache()
        cache.redis_client = mock_redis
        
        await cache.invalidate("test-prompt")
        
        mock_redis.delete.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_cache_stats(self, mock_env_vars, mock_redis):
        """Test getting cache statistics"""
        cache = ModelCache()
        cache.redis_client = mock_redis
        
        # Mock Redis info
        mock_redis.info.return_value = {
            'keyspace_hits': 100,
            'keyspace_misses': 20,
            'used_memory': 1024000
        }
        
        stats = await cache.get_stats()
        
        assert stats is not None
        assert 'hits' in stats or 'keyspace_hits' in stats


class TestFallbackHandler:
    """Test suite for Fallback Handler"""
    
    def test_init(self):
        """Test FallbackHandler initialization"""
        handler = FallbackHandler()
        assert handler is not None
    
    @pytest.mark.asyncio
    async def test_execute_with_fallback(self):
        """Test executing function with fallback"""
        handler = FallbackHandler()
        
        # Primary function that fails
        async def primary_func():
            raise Exception("Primary failed")
        
        # Fallback function that succeeds
        async def fallback_func():
            return {"success": True, "source": "fallback"}
        
        result = await handler.execute_with_fallback(
            primary_func=primary_func,
            fallback_func=fallback_func
        )
        
        assert result['success'] is True
        assert result['source'] == 'fallback'
    
    @pytest.mark.asyncio
    async def test_execute_with_retries(self):
        """Test executing with retry logic"""
        handler = FallbackHandler()
        
        call_count = 0
        
        async def flaky_func():
            nonlocal call_count
            call_count += 1
            if call_count < 3:
                raise Exception("Temporary failure")
            return {"success": True}
        
        result = await handler.execute_with_retries(
            func=flaky_func,
            max_retries=3,
            backoff_factor=0.1
        )
        
        assert result['success'] is True
        assert call_count == 3
    
    @pytest.mark.asyncio
    async def test_circuit_breaker_open(self):
        """Test circuit breaker opening on repeated failures"""
        handler = FallbackHandler()
        
        # Simulate multiple failures to open circuit
        for _ in range(5):
            await handler.record_failure("test-service")
        
        is_open = handler.is_circuit_open("test-service")
        
        assert is_open is True
    
    @pytest.mark.asyncio
    async def test_circuit_breaker_closed(self):
        """Test circuit breaker closed state"""
        handler = FallbackHandler()
        
        # Record success
        await handler.record_success("test-service")
        
        is_open = handler.is_circuit_open("test-service")
        
        assert is_open is False
    
    @pytest.mark.asyncio
    async def test_get_fallback_sequence(self):
        """Test getting fallback sequence for service"""
        handler = FallbackHandler()
        
        sequence = handler.get_fallback_sequence("openai")
        
        assert sequence is not None
        assert isinstance(sequence, list)
        assert len(sequence) > 0
        assert "anthropic" in sequence or "google" in sequence
    
    @pytest.mark.asyncio
    async def test_health_check(self):
        """Test service health check"""
        handler = FallbackHandler()
        
        # Mock healthy service
        with patch.object(handler, '_check_service_health') as mock_check:
            mock_check.return_value = True
            
            is_healthy = await handler.check_health("test-service")
            
            assert is_healthy is True
