"""
Email notification service using SendGrid.
"""
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail, Email, To, Content
import os
from typing import List, Optional
from dotenv import load_dotenv

load_dotenv()

SENDGRID_API_KEY = os.getenv("SENDGRID_API_KEY")
SENDGRID_FROM_EMAIL = os.getenv("SENDGRID_FROM_EMAIL", "noreply@ia2good.com")


class EmailService:
    """Service for sending emails via SendGrid."""
    
    def __init__(self):
        self.client = SendGridAPIClient(SENDGRID_API_KEY) if SENDGRID_API_KEY else None
    
    def send_email(
        self,
        to_email: str,
        subject: str,
        html_content: str,
        plain_content: Optional[str] = None,
        from_email: Optional[str] = None
    ) -> bool:
        """
        Send an email.
        
        Args:
            to_email: Recipient email address
            subject: Email subject
            html_content: HTML content of email
            plain_content: Plain text content (optional)
            from_email: Sender email (optional, uses default if not provided)
            
        Returns:
            True if email sent successfully, False otherwise
        """
        if not self.client:
            print("SendGrid not configured. Email not sent.")
            return False
        
        try:
            message = Mail(
                from_email=from_email or SENDGRID_FROM_EMAIL,
                to_emails=to_email,
                subject=subject,
                html_content=html_content,
                plain_text_content=plain_content or html_content
            )
            
            response = self.client.send(message)
            return response.status_code in [200, 201, 202]
            
        except Exception as e:
            print(f"Error sending email: {e}")
            return False
    
    def send_bulk_email(
        self,
        to_emails: List[str],
        subject: str,
        html_content: str,
        plain_content: Optional[str] = None
    ) -> dict:
        """
        Send email to multiple recipients.
        
        Args:
            to_emails: List of recipient email addresses
            subject: Email subject
            html_content: HTML content of email
            plain_content: Plain text content (optional)
            
        Returns:
            Dict with success/failure counts
        """
        results = {"success": 0, "failed": 0}
        
        for email in to_emails:
            if self.send_email(email, subject, html_content, plain_content):
                results["success"] += 1
            else:
                results["failed"] += 1
        
        return results
    
    def send_verification_email(self, to_email: str, verification_token: str) -> bool:
        """Send email verification email."""
        verification_url = f"{os.getenv('EMAIL_VERIFICATION_URL')}?token={verification_token}"
        
        html_content = f"""
        <html>
            <body>
                <h2>Welcome to IA2GOOD!</h2>
                <p>Please verify your email address by clicking the link below:</p>
                <p><a href="{verification_url}">Verify Email</a></p>
                <p>If you didn't create an account, you can safely ignore this email.</p>
            </body>
        </html>
        """
        
        return self.send_email(
            to_email=to_email,
            subject="Verify your IA2GOOD account",
            html_content=html_content
        )
    
    def send_password_reset_email(self, to_email: str, reset_token: str) -> bool:
        """Send password reset email."""
        reset_url = f"{os.getenv('PASSWORD_RESET_URL')}?token={reset_token}"
        
        html_content = f"""
        <html>
            <body>
                <h2>Password Reset Request</h2>
                <p>You requested to reset your password. Click the link below to proceed:</p>
                <p><a href="{reset_url}">Reset Password</a></p>
                <p>This link will expire in 1 hour.</p>
                <p>If you didn't request this, you can safely ignore this email.</p>
            </body>
        </html>
        """
        
        return self.send_email(
            to_email=to_email,
            subject="Reset your IA2GOOD password",
            html_content=html_content
        )


# Singleton instance
email_service = EmailService()
