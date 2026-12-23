import os
import smtplib
import ssl
import textwrap
from email.message import EmailMessage

from dotenv import load_dotenv


def main():
    # Load environment variables
    load_dotenv()

    email_sender = os.getenv("EMAIL_SENDER")
    email_password = os.getenv("EMAIL_PASSWORD")
    email_receiver = "mup8455@gmail.com"
    subject = "Hey, it's me Python!"

    body = textwrap.dedent("""
    Hello!

    Just wanted to check in.
    I'm sending this from the Email Sender application.

    Best regards,
    mup
    """)

    em = create_email(email_sender, email_receiver, subject, body)

    # Gmail's SMTP server address
    smtp_server = "smtp.gmail.com"

    # Standard port used for SMTP connections with implicit SSL/TLS encryption
    smtp_port = 465

    # Python's general-purpose SSL/TLS functionality with secure defaults
    context = ssl.create_default_context()

    # Establish a secure SMTP connection using the configured settings
    with smtplib.SMTP_SSL(smtp_server, smtp_port, context=context) as smtp:
        # Authenticate with the email provider using your account credentials
        smtp.login(email_sender, email_password)
        
        # Send the email
        smtp.sendmail(email_sender, email_receiver, em.as_string())


def create_email(sender, receiver, subject, body):
    """Create and return an EmailMessage object."""
    em = EmailMessage()

    # Set email headers
    em["From"] = sender
    em["To"] = receiver
    em["Subject"] = subject
    
    # Set email body
    em.set_content(body)

    return em


if __name__ == "__main__":
    main()
