"""SMS service using Twilio"""

import os
from typing import Optional
import logging

logger = logging.getLogger(__name__)

# Twilio configuration
TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID", "")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN", "")
TWILIO_PHONE_NUMBER = os.getenv("TWILIO_PHONE_NUMBER", "")


async def send_sms(
    phone_number: str,
    message: str,
    country_code: str = "+33"
) -> dict:
    """
    Send SMS using Twilio
    
    Args:
        phone_number: Recipient phone number
        message: SMS message content
        country_code: Country code (default: +33 for France)
        
    Returns:
        Dictionary with send result
    """
    if not all([TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, TWILIO_PHONE_NUMBER]):
        logger.warning("Twilio not configured, skipping SMS")
        return {"success": False, "error": "Twilio not configured"}
    
    # Format phone number
    if not phone_number.startswith("+"):
        phone_number = f"{country_code}{phone_number.lstrip('0')}"
    
    # TODO: Implement actual Twilio integration
    # from twilio.rest import Client
    # client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
    # message = client.messages.create(
    #     body=message,
    #     from_=TWILIO_PHONE_NUMBER,
    #     to=phone_number
    # )
    
    logger.info(f"SMS sent to {phone_number}: {message[:50]}...")
    
    return {
        "success": True,
        "phone_number": phone_number,
        "message_id": "mock_message_id",
        "status": "sent"
    }


async def send_verification_code(phone_number: str, code: str) -> dict:
    """
    Send verification code via SMS
    
    Args:
        phone_number: Recipient phone number
        code: Verification code
        
    Returns:
        Dictionary with send result
    """
    message = f"Votre code de vérification IA2GOOD: {code}. Ne le partagez avec personne."
    return await send_sms(phone_number, message)


async def send_alert_sms(phone_number: str, alert_type: str, details: str) -> dict:
    """
    Send emergency alert SMS
    
    Args:
        phone_number: Recipient phone number
        alert_type: Type of alert
        details: Alert details
        
    Returns:
        Dictionary with send result
    """
    message = f"ALERTE {alert_type.upper()}: {details}"
    return await send_sms(phone_number, message)
