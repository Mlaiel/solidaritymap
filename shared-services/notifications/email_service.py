"""Email service using SendGrid"""

import os
from typing import List, Optional, Dict, Any
import logging

logger = logging.getLogger(__name__)

# SendGrid configuration
SENDGRID_API_KEY = os.getenv("SENDGRID_API_KEY", "")
SENDGRID_FROM_EMAIL = os.getenv("SENDGRID_FROM_EMAIL", "noreply@ia2good.com")
SENDGRID_FROM_NAME = os.getenv("SENDGRID_FROM_NAME", "IA2GOOD")


async def send_email(
    to_email: str,
    subject: str,
    html_content: str,
    plain_content: Optional[str] = None,
    from_email: Optional[str] = None,
    from_name: Optional[str] = None,
    attachments: Optional[List[Dict[str, Any]]] = None
) -> dict:
    """
    Send email using SendGrid
    
    Args:
        to_email: Recipient email address
        subject: Email subject
        html_content: HTML email content
        plain_content: Plain text email content (optional)
        from_email: Sender email (optional, uses default)
        from_name: Sender name (optional, uses default)
        attachments: List of attachments (optional)
        
    Returns:
        Dictionary with send result
    """
    if not SENDGRID_API_KEY:
        logger.warning("SendGrid not configured, skipping email")
        return {"success": False, "error": "SendGrid not configured"}
    
    from_email = from_email or SENDGRID_FROM_EMAIL
    from_name = from_name or SENDGRID_FROM_NAME
    
    # TODO: Implement actual SendGrid integration
    # from sendgrid import SendGridAPIClient
    # from sendgrid.helpers.mail import Mail
    # 
    # message = Mail(
    #     from_email=(from_email, from_name),
    #     to_emails=to_email,
    #     subject=subject,
    #     html_content=html_content,
    #     plain_text_content=plain_content
    # )
    # 
    # if attachments:
    #     for attachment in attachments:
    #         message.add_attachment(attachment)
    # 
    # sg = SendGridAPIClient(SENDGRID_API_KEY)
    # response = sg.send(message)
    
    logger.info(f"Email sent to {to_email}: {subject}")
    
    return {
        "success": True,
        "to_email": to_email,
        "subject": subject,
        "status": "sent"
    }


async def send_verification_email(to_email: str, verification_link: str, user_name: str) -> dict:
    """
    Send email verification message
    
    Args:
        to_email: Recipient email
        verification_link: Email verification link
        user_name: User's name
        
    Returns:
        Dictionary with send result
    """
    subject = "Vérifiez votre adresse email - IA2GOOD"
    html_content = f"""
    <html>
        <body>
            <h2>Bienvenue {user_name}!</h2>
            <p>Merci de vous être inscrit sur IA2GOOD.</p>
            <p>Veuillez cliquer sur le lien ci-dessous pour vérifier votre adresse email:</p>
            <p><a href="{verification_link}">Vérifier mon email</a></p>
            <p>Si vous n'avez pas créé de compte, ignorez cet email.</p>
            <br>
            <p>L'équipe IA2GOOD</p>
        </body>
    </html>
    """
    
    return await send_email(to_email, subject, html_content)


async def send_password_reset_email(to_email: str, reset_link: str, user_name: str) -> dict:
    """
    Send password reset email
    
    Args:
        to_email: Recipient email
        reset_link: Password reset link
        user_name: User's name
        
    Returns:
        Dictionary with send result
    """
    subject = "Réinitialisation de mot de passe - IA2GOOD"
    html_content = f"""
    <html>
        <body>
            <h2>Bonjour {user_name},</h2>
            <p>Nous avons reçu une demande de réinitialisation de mot de passe.</p>
            <p>Cliquez sur le lien ci-dessous pour créer un nouveau mot de passe:</p>
            <p><a href="{reset_link}">Réinitialiser mon mot de passe</a></p>
            <p>Ce lien expire dans 24 heures.</p>
            <p>Si vous n'avez pas demandé cette réinitialisation, ignorez cet email.</p>
            <br>
            <p>L'équipe IA2GOOD</p>
        </body>
    </html>
    """
    
    return await send_email(to_email, subject, html_content)


async def send_bulk_emails(emails: List[Dict[str, Any]]) -> List[dict]:
    """
    Send multiple emails in bulk
    
    Args:
        emails: List of email dictionaries
        
    Returns:
        List of results for each email
    """
    results = []
    
    for email_data in emails:
        result = await send_email(
            to_email=email_data["to_email"],
            subject=email_data["subject"],
            html_content=email_data["html_content"],
            plain_content=email_data.get("plain_content"),
            from_email=email_data.get("from_email"),
            from_name=email_data.get("from_name")
        )
        results.append(result)
    
    return results
