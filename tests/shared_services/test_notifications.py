"""
Unit tests for Notification Services
Tests push, SMS, email, and WebSocket notification services
"""
import pytest
from unittest.mock import Mock, MagicMock, patch, AsyncMock
import sys
import os

# Add shared-services to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../shared-services'))

from notifications.push_service import PushNotificationService
from notifications.sms_service import SMSService
from notifications.email_service import EmailService


class TestPushNotificationService:
    """Test suite for Push Notification Service"""
    
    def test_init(self, mock_env_vars):
        """Test PushNotificationService initialization"""
        service = PushNotificationService()
        assert service is not None
    
    @pytest.mark.asyncio
    async def test_send_push_notification(self, mock_env_vars):
        """Test sending push notification"""
        service = PushNotificationService()
        
        # Mock Firebase admin
        with patch('firebase_admin.messaging.send') as mock_send:
            mock_send.return_value = "message-id-123"
            
            result = await service.send_notification(
                device_token="test-device-token",
                title="Test Notification",
                body="This is a test message",
                data={'key': 'value'}
            )
            
            assert result is not None
            assert result['success'] is True
            assert 'message_id' in result
    
    @pytest.mark.asyncio
    async def test_send_push_notification_failure(self, mock_env_vars):
        """Test push notification sending failure"""
        service = PushNotificationService()
        
        # Mock Firebase admin to raise exception
        with patch('firebase_admin.messaging.send') as mock_send:
            mock_send.side_effect = Exception("Firebase error")
            
            result = await service.send_notification(
                device_token="invalid-token",
                title="Test",
                body="Test"
            )
            
            assert result['success'] is False
            assert 'error' in result
    
    @pytest.mark.asyncio
    async def test_send_multicast_notification(self, mock_env_vars):
        """Test sending notification to multiple devices"""
        service = PushNotificationService()
        
        device_tokens = ["token1", "token2", "token3"]
        
        with patch('firebase_admin.messaging.send_multicast') as mock_send:
            mock_response = Mock()
            mock_response.success_count = 3
            mock_response.failure_count = 0
            mock_send.return_value = mock_response
            
            result = await service.send_multicast(
                device_tokens=device_tokens,
                title="Test",
                body="Test message"
            )
            
            assert result['success_count'] == 3
            assert result['failure_count'] == 0
    
    @pytest.mark.asyncio
    async def test_send_topic_notification(self, mock_env_vars):
        """Test sending notification to topic"""
        service = PushNotificationService()
        
        with patch('firebase_admin.messaging.send') as mock_send:
            mock_send.return_value = "message-id-456"
            
            result = await service.send_to_topic(
                topic="ia2good-alerts",
                title="Alert",
                body="New alert available"
            )
            
            assert result['success'] is True


class TestSMSService:
    """Test suite for SMS Service"""
    
    def test_init(self, mock_env_vars):
        """Test SMSService initialization"""
        service = SMSService()
        assert service is not None
    
    @pytest.mark.asyncio
    async def test_send_sms(self, mock_env_vars):
        """Test sending SMS"""
        service = SMSService()
        
        # Mock Twilio client
        with patch.object(service, 'client') as mock_client:
            mock_message = Mock()
            mock_message.sid = "SM123456"
            mock_message.status = "sent"
            mock_client.messages.create.return_value = mock_message
            
            result = await service.send_sms(
                phone_number="+1234567890",
                message="Test SMS message"
            )
            
            assert result['success'] is True
            assert result['message_id'] == "SM123456"
            assert result['status'] == "sent"
    
    @pytest.mark.asyncio
    async def test_send_sms_failure(self, mock_env_vars):
        """Test SMS sending failure"""
        service = SMSService()
        
        # Mock Twilio client to raise exception
        with patch.object(service, 'client') as mock_client:
            mock_client.messages.create.side_effect = Exception("Twilio error")
            
            result = await service.send_sms(
                phone_number="+1234567890",
                message="Test"
            )
            
            assert result['success'] is False
            assert 'error' in result
    
    @pytest.mark.asyncio
    async def test_send_verification_code(self, mock_env_vars):
        """Test sending verification code via SMS"""
        service = SMSService()
        
        with patch.object(service, 'client') as mock_client:
            mock_message = Mock()
            mock_message.sid = "SM789012"
            mock_message.status = "sent"
            mock_client.messages.create.return_value = mock_message
            
            result = await service.send_verification_code(
                phone_number="+1234567890",
                code="123456"
            )
            
            assert result['success'] is True
            assert "123456" in mock_client.messages.create.call_args[1]['body']
    
    @pytest.mark.asyncio
    async def test_send_bulk_sms(self, mock_env_vars):
        """Test sending SMS to multiple recipients"""
        service = SMSService()
        
        phone_numbers = ["+1234567890", "+0987654321"]
        
        with patch.object(service, 'send_sms') as mock_send:
            mock_send.return_value = {'success': True, 'message_id': 'SM123'}
            
            results = await service.send_bulk_sms(
                phone_numbers=phone_numbers,
                message="Bulk test message"
            )
            
            assert len(results) == 2
            assert all(r['success'] for r in results)


class TestEmailService:
    """Test suite for Email Service"""
    
    def test_init(self, mock_env_vars):
        """Test EmailService initialization"""
        service = EmailService()
        assert service is not None
    
    @pytest.mark.asyncio
    async def test_send_email(self, mock_env_vars):
        """Test sending email"""
        service = EmailService()
        
        # Mock SendGrid client
        with patch.object(service, 'client') as mock_client:
            mock_response = Mock()
            mock_response.status_code = 202
            mock_client.send.return_value = mock_response
            
            result = await service.send_email(
                to_email="test@example.com",
                subject="Test Email",
                body="This is a test email",
                from_email="noreply@ia2good.com"
            )
            
            assert result['success'] is True
            assert result['status_code'] == 202
    
    @pytest.mark.asyncio
    async def test_send_email_with_html(self, mock_env_vars):
        """Test sending HTML email"""
        service = EmailService()
        
        with patch.object(service, 'client') as mock_client:
            mock_response = Mock()
            mock_response.status_code = 202
            mock_client.send.return_value = mock_response
            
            result = await service.send_email(
                to_email="test@example.com",
                subject="Test",
                body="Plain text",
                html_body="<h1>HTML Test</h1>"
            )
            
            assert result['success'] is True
    
    @pytest.mark.asyncio
    async def test_send_email_failure(self, mock_env_vars):
        """Test email sending failure"""
        service = EmailService()
        
        with patch.object(service, 'client') as mock_client:
            mock_client.send.side_effect = Exception("SendGrid error")
            
            result = await service.send_email(
                to_email="test@example.com",
                subject="Test",
                body="Test"
            )
            
            assert result['success'] is False
            assert 'error' in result
    
    @pytest.mark.asyncio
    async def test_send_template_email(self, mock_env_vars):
        """Test sending template-based email"""
        service = EmailService()
        
        with patch.object(service, 'client') as mock_client:
            mock_response = Mock()
            mock_response.status_code = 202
            mock_client.send.return_value = mock_response
            
            result = await service.send_template_email(
                to_email="test@example.com",
                template_id="welcome-template",
                template_data={'name': 'John Doe', 'code': '123456'}
            )
            
            assert result['success'] is True
    
    @pytest.mark.asyncio
    async def test_send_verification_email(self, mock_env_vars):
        """Test sending verification email"""
        service = EmailService()
        
        with patch.object(service, 'send_template_email') as mock_send:
            mock_send.return_value = {'success': True}
            
            result = await service.send_verification_email(
                to_email="test@example.com",
                verification_link="https://ia2good.com/verify?token=abc123"
            )
            
            assert result['success'] is True
    
    @pytest.mark.asyncio
    async def test_send_password_reset_email(self, mock_env_vars):
        """Test sending password reset email"""
        service = EmailService()
        
        with patch.object(service, 'send_template_email') as mock_send:
            mock_send.return_value = {'success': True}
            
            result = await service.send_password_reset_email(
                to_email="test@example.com",
                reset_link="https://ia2good.com/reset?token=xyz789"
            )
            
            assert result['success'] is True
    
    @pytest.mark.asyncio
    async def test_send_bulk_email(self, mock_env_vars):
        """Test sending bulk emails"""
        service = EmailService()
        
        recipients = [
            "user1@example.com",
            "user2@example.com",
            "user3@example.com"
        ]
        
        with patch.object(service, 'send_email') as mock_send:
            mock_send.return_value = {'success': True}
            
            results = await service.send_bulk_email(
                recipients=recipients,
                subject="Bulk Test",
                body="Bulk message"
            )
            
            assert len(results) == 3
            assert all(r['success'] for r in results)
