# Email Sender

A simple Python application that sends emails through Gmail using Python's built-in SMTP functionality and implicit TLS encryption.

## Description

A practice project focused on learning Python development, email automation, SMTP communication, and environment variable management.

The application uses separate functions to construct email messages and handle secure SMTP authentication and transmission.

## Requirements

- Python 3.14+
- python-dotenv

## Setup

1. Clone or download the repository.
2. Create a `.env` file in the project root.
3. Copy the contents of `.env.example` into `.env`.
4. Replace the placeholder values with your Gmail address and Google App Password.

## Running the application

Run the following command from the project root:

```bash
python src/main.py
```