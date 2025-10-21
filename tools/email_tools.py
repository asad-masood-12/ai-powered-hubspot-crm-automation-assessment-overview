import requests
from typing import Dict, Any, List
from utils.error_handler import handle_errors, log_function_call, EmailException, logger

class EmailTools:
    """Tools for sending email notifications"""
    
    def __init__(self, api_key: str, config: Dict[str, Any]):
        self.api_key = api_key
        self.api_url = config['email']['api_url']
        self.from_email = config['email']['from_email']
        self.from_name = config['email']['from_name']
        self.headers = {
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json'
        }
    
    @handle_errors
    @log_function_call
    def send_email(
        self, 
        to_email: str, 
        subject: str, 
        content: str,
        to_name: str = None
    ) -> Dict[str, Any]:
        """
        Send an email notification using SendGrid
        
        Args:
            to_email: Recipient email address
            subject: Email subject
            content: Email content (HTML or plain text)
            to_name: Recipient name (optional)
        
        Returns:
            Dict containing success status
        """
        payload = {
            "personalizations": [
                {
                    "to": [
                        {
                            "email": to_email,
                            "name": to_name or to_email
                        }
                    ],
                    "subject": subject
                }
            ],
            "from": {
                "email": self.from_email,
                "name": self.from_name
            },
            "content": [
                {
                    "type": "text/html",
                    "value": content
                }
            ]
        }
        
        logger.info(f"Sending email to: {to_email}")
        
        response = requests.post(self.api_url, json=payload, headers=self.headers)
        
        if response.status_code in [200, 202]:
            return {
                "success": True,
                "message": f"Email sent successfully to {to_email}"
            }
        else:
            error_msg = response.text
            raise EmailException(f"Failed to send email: {error_msg}")
    
    def format_confirmation_email(
        self, 
        operation: str, 
        entity_type: str, 
        details: Dict[str, Any]
    ) -> str:
        """
        Format a confirmation email based on operation type
        
        Args:
            operation: Operation performed (create, update)
            entity_type: Type of entity (contact, deal)
            details: Details of the operation
        
        Returns:
            Formatted HTML email content
        """
        html_content = f"""
        <html>
        <body style="font-family: Arial, sans-serif; padding: 20px; background-color: #f4f4f4;">
            <div style="max-width: 600px; margin: 0 auto; background-color: white; padding: 30px; border-radius: 10px;">
                <h2 style="color: #333;">Operation Confirmation</h2>
                <p>Your HubSpot CRM operation has been completed successfully!</p>
                
                <div style="background-color: #f8f9fa; padding: 15px; border-radius: 5px; margin: 20px 0;">
                    <p><strong>Operation:</strong> {operation.capitalize()} {entity_type.capitalize()}</p>
                    <p><strong>Status:</strong> <span style="color: green;">✓ Success</span></p>
                </div>
                
                <h3 style="color: #333;">Details:</h3>
                <ul style="background-color: #f8f9fa; padding: 20px; border-radius: 5px;">
        """
        
        for key, value in details.items():
            html_content += f"<li><strong>{key.replace('_', ' ').title()}:</strong> {value}</li>"
        
        html_content += """
                </ul>
                
                <p style="margin-top: 30px; color: #666; font-size: 12px;">
                    This is an automated notification from the AI Agent System.
                </p>
            </div>
        </body>
        </html>
        """
        
        return html_content