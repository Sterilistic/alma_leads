"""
Email service for sending notifications
"""
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import List
from app.core.config import settings

class EmailService:
    def __init__(self):
        self.smtp_host = settings.SMTP_HOST
        self.smtp_port = settings.SMTP_PORT
        self.smtp_username = settings.SMTP_USERNAME
        self.smtp_password = settings.SMTP_PASSWORD
        self.smtp_use_tls = settings.SMTP_USE_TLS
    
    async def send_email(self, to_email: str, subject: str, body: str, is_html: bool = False):
        """Send an email"""
        try:
            print(f"Attempting to send email to: {to_email}")
            print(f"Subject: {subject}")
            
            msg = MIMEMultipart()
            msg['From'] = self.smtp_username
            msg['To'] = to_email
            msg['Subject'] = subject
            
            if is_html:
                msg.attach(MIMEText(body, 'html'))
            else:
                msg.attach(MIMEText(body, 'plain'))
            
            with smtplib.SMTP(self.smtp_host, self.smtp_port) as server:
                if self.smtp_use_tls:
                    server.starttls()
                server.login(self.smtp_username, self.smtp_password)
                server.send_message(msg)
            
            print(f"Email sent successfully to: {to_email}")
            return True
        except Exception as e:
            print(f"Error sending email to {to_email}: {e}")
            return False
    
    async def send_prospect_confirmation(self, prospect_email: str, first_name: str):
        """Send confirmation email to prospect"""
        subject = "Thank you for your interest - Lead Submission Confirmed"
        body = f"""
        Dear {first_name},
        
        Thank you for your interest in our legal services. We have received your application and will review it shortly.
        
        Our team will reach out to you within 2-3 business days.
        
        Best regards,
        The Legal Team
        """
        return await self.send_email(prospect_email, subject, body)
    
    async def send_attorney_notification(self, attorney_email: str, lead_data: dict):
        """Send notification email to attorney about new lead"""
        subject = "New Lead Submission - Action Required"
        body = f"""
        A new lead has been submitted:
        
        Name: {lead_data['first_name']} {lead_data['last_name']}
        Email: {lead_data['email']}
        Resume: {lead_data['resume_path']}
        
        Please review and reach out to the prospect.
        
        Best regards,
        Lead Management System
        """
        return await self.send_email(attorney_email, subject, body)

# Global email service instance
email_service = EmailService()
