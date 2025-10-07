"""
SMS notification service using Twilio.
"""
from twilio.rest import Client
from twilio.base.exceptions import TwilioRestException
import os
from typing import Optional
from dotenv import load_dotenv

load_dotenv()

TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_PHONE_NUMBER = os.getenv("TWILIO_PHONE_NUMBER")


class SMSService:
    """Service for sending SMS via Twilio."""
    
    def __init__(self):
        if TWILIO_ACCOUNT_SID and TWILIO_AUTH_TOKEN:
            self.client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
        else:
            self.client = None
    
    def send_sms(
        self,
        to_phone: str,
        message: str,
        from_phone: Optional[str] = None
    ) -> bool:
        """
        Send an SMS message.
        
        Args:
            to_phone: Recipient phone number (E.164 format: +1234567890)
            message: SMS message content
            from_phone: Sender phone number (optional, uses default if not provided)
            
        Returns:
            True if SMS sent successfully, False otherwise
        """
        if not self.client:
            print("Twilio not configured. SMS not sent.")
            return False
        
        try:
            message_obj = self.client.messages.create(
                body=message,
                from_=from_phone or TWILIO_PHONE_NUMBER,
                to=to_phone
            )
            
            return message_obj.sid is not None
            
        except TwilioRestException as e:
            print(f"Error sending SMS: {e}")
            return False
    
    def send_verification_sms(self, to_phone: str, verification_code: str) -> bool:
        """
        Send SMS verification code.
        
        Args:
            to_phone: Recipient phone number
            verification_code: Verification code
            
        Returns:
            True if SMS sent successfully
        """
        message = f"Your IA2GOOD verification code is: {verification_code}"
        return self.send_sms(to_phone, message)
    
    def send_2fa_code(self, to_phone: str, code: str) -> bool:
        """
        Send 2FA code via SMS.
        
        Args:
            to_phone: Recipient phone number
            code: 2FA code
            
        Returns:
            True if SMS sent successfully
        """
        message = f"Your IA2GOOD 2FA code is: {code}. Valid for 5 minutes."
        return self.send_sms(to_phone, message)
    
    def send_alert(self, to_phone: str, alert_message: str) -> bool:
        """
        Send an alert SMS.
        
        Args:
            to_phone: Recipient phone number
            alert_message: Alert message
            
        Returns:
            True if SMS sent successfully
        """
        message = f"IA2GOOD Alert: {alert_message}"
        return self.send_sms(to_phone, message)


# Singleton instance
sms_service = SMSService()
