import os
from dotenv import load_dotenv
# Import EmailMessage class directly from Python's Email library's message 
# module, so you can create email message objects later. It provides 
# functionality for things like headers, message content, attachments, and 
# formatting.
from email.message import EmailMessage
# Import Python's ssl module. SSL stands for Secure Sockets Layer. Although 
# SSL itself is outdated and has been superseded by TLS (Transport Layer 
# Security), Python retains the ssl module name. This module provides 
# functionality for encrypted network connections
import ssl
# Import's Python's SMTP client module. SMTP stands for Simple Mail Transfer 
# Protocol. It's the protocol used to send emails between mail servers. 
# smtplib gives Python the functionality to communicate with an SMTP server, 
# authenticate, and send emails.
import smtplib
# load_dotenv() reads your .env file and loads its variables into your 
# application's environment so Python can retrieve them through os
load_dotenv()


def create_email(sender, receiver, subject, body):
    em = EmailMessage()
    # EmailMessage implements special functionality that allows you to interact 
    # with its email headers using dictionary-like syntax
    em["From"] = sender
    em["To"] = receiver
    em["Subject"] = subject
    # set_content method tells the object what the actual body of the email should 
    # contain
    em.set_content(body)

    return em


email_sender = os.getenv("EMAIL_SENDER")
email_password = os.getenv("EMAIL_PASSWORD")

email_receiver = "mup8455@gmail.com"
subject = "Hey, it's me Python!"
body = """
Just saying hello from your Email Sender application :D
"""

em = create_email(email_sender, email_receiver, subject, body)

# This creates a default SSL/TLS context. When your application connects to 
# Gmail's mail server, you want that connection to be encrypted. This context 
# helps configure the security requirements for that connection.
# create_default_context() establishes sensible security defaults, including 
# certificate verification. 
context = ssl.create_default_context()

# SMTP_SSL establishes an SMTP connection using SSL/TLS encryption
# smtp.gmail.com is Gmail's SMTP server address
# 465 is the port used for SMTP over implicit TLS
with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as smtp:
    # This authenticates you with Gmail. Without successful authentification, 
    # Gmail won't allow your application to send email through that account
    smtp.login(email_sender, email_password)
    # This is where your actual email gets sent. 
    # as_string method converts your email object into the formatted text that 
    # can be transmitted through SMTP
    smtp.sendmail(email_sender, email_receiver, em.as_string())
