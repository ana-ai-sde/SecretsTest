"""
Secure Configuration Module

This module loads sensitive credentials from environment variables instead of
hardcoding them. This prevents accidental exposure of secrets in version control.

Usage:
    1. Copy .env.example to .env
    2. Fill in your actual credentials in .env
    3. Never commit .env to version control
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def get_env_variable(var_name, default=None):
    """
    Get environment variable or return default/raise exception.

    Args:
        var_name: Name of the environment variable
        default: Default value if variable is not set

    Returns:
        Value of the environment variable

    Raises:
        EnvironmentError: If variable is not set and no default provided
    """
    value = os.environ.get(var_name, default)
    if value is None:
        raise EnvironmentError(
            f"Environment variable {var_name} is not set. "
            f"Please check your .env file."
        )
    return value

# AWS Credentials
AWS_ACCESS_KEY_ID = get_env_variable('AWS_ACCESS_KEY_ID', '')
AWS_ACCESS_SECRET_KEY = get_env_variable('AWS_ACCESS_SECRET_KEY', '')
MWS_AUTH_TOKEN = get_env_variable('MWS_AUTH_TOKEN', '')

# Google Credentials
GCP_PRIVATE_KEY_ID = get_env_variable('GCP_PRIVATE_KEY_ID', '')
GCP_PRIVATE_KEY = get_env_variable('GCP_PRIVATE_KEY', '')
GOOGLE_API_KEY = get_env_variable('GOOGLE_API_KEY', '')
GOOGLE_CAPTCHA_KEY = get_env_variable('GOOGLE_CAPTCHA_KEY', '')

# GitHub Credentials
GITHUB_KEY = get_env_variable('GITHUB_KEY', '')
GITHUB_CLIENT_ID = get_env_variable('GITHUB_CLIENT_ID', '')
GITHUB_APP_SECRET = get_env_variable('GITHUB_APP_SECRET', '')
GITHUB_OAUTH_CLIENT_ID = get_env_variable('GITHUB_OAUTH_CLIENT_ID', '')
GITHUB_OAUTH_SECRET = get_env_variable('GITHUB_OAUTH_SECRET', '')

# Slack Credentials
SLACK_CLIENT_ID = get_env_variable('SLACK_CLIENT_ID', '')
SLACK_CLIENT_SECRET = get_env_variable('SLACK_CLIENT_SECRET', '')
SLACK_SIGNING_SECRET = get_env_variable('SLACK_SIGNING_SECRET', '')
SLACK_APP_TOKEN = get_env_variable('SLACK_APP_TOKEN', '')
SLACK_OAUTH_ACCESS_TOKEN = get_env_variable('SLACK_OAUTH_ACCESS_TOKEN', '')
SLACK_WEBHOOK = get_env_variable('SLACK_WEBHOOK', '')

# Stripe Credentials
STRIPE_SECRET_KEY = get_env_variable('STRIPE_SECRET_KEY', '')
STRIPE_PUBLISHABLE_KEY = get_env_variable('STRIPE_PUBLISHABLE_KEY', '')
STRIPE_RESTRICTED_KEY = get_env_variable('STRIPE_RESTRICTED_KEY', '')

# Facebook Credentials
FACEBOOK_ACCESS_TOKEN = get_env_variable('FACEBOOK_ACCESS_TOKEN', '')

# Square Credentials
SQUARE_ACCESS_TOKEN = get_env_variable('SQUARE_ACCESS_TOKEN', '')
SQUARE_OAUTH_SECRET = get_env_variable('SQUARE_OAUTH_SECRET', '')

# PayPal Credentials
PAYPAL_BRAINTREE_ACCESS_TOKEN = get_env_variable('PAYPAL_BRAINTREE_ACCESS_TOKEN', '')

# Twilio Credentials
TWILIO_API_KEY = get_env_variable('TWILIO_API_KEY', '')
TWILIO_ACCOUNT_SID = get_env_variable('TWILIO_ACCOUNT_SID', '')
TWILIO_APP_SID = get_env_variable('TWILIO_APP_SID', '')

# Mailgun Credentials
MAILGUN_API_KEY = get_env_variable('MAILGUN_API_KEY', '')

# Database Credentials
DATABASE_PASSWORD = get_env_variable('DATABASE_PASSWORD', '')
REDIS_PASSWORD = get_env_variable('REDIS_PASSWORD', '')
POSTGRES_PASSWORD = get_env_variable('POSTGRES_PASSWORD', '')
PASSWORD = get_env_variable('PASSWORD', '')

# Application Secrets
APP_SECRET = get_env_variable('APP_SECRET', '')
API_KEY = get_env_variable('API_KEY', '')
APIKEY = get_env_variable('APIKEY', '')
ACCESS_TOKEN = get_env_variable('ACCESS_TOKEN', '')

# Generic Credentials for Password Sinks
SOURCE_1 = get_env_variable('SOURCE_1', '')
SOURCE_2 = get_env_variable('SOURCE_2', '')
SOURCE_3 = get_env_variable('SOURCE_3', '')
SOURCE_4 = get_env_variable('SOURCE_4', '')
SOURCE_5 = get_env_variable('SOURCE_5', '')
SOURCE_6 = get_env_variable('SOURCE_6', '')
SOURCE_7 = get_env_variable('SOURCE_7', '')

# GitHub Hashes (not sensitive - kept for backwards compatibility)
GITHUB_COMMIT_SHA_HASH = '120ba2f7db8affd023e83964e5d8afbd10d20fe8'
COMMIT_SHA = '637831c685a5f906c65d6af8389e7988619a3514'
LATEST = '699865bd61fda628b0bea3080ae73d5f11572a74'

# Public Keys (not sensitive - public keys are meant to be shared)
PUBLIC_KEY_SSH = 'AAAAB3NzaC1yc2EAAAADAQABAAAAgQCqGKukO1De7zhZj6+H0qtjTkVxwTCpvKe4eCZ0FPqri0cb2JZfXJ/DgYSF6vUpwmJG8wVQZKjeGcjDOL5UlsuusFncCzWBQ7RKNUSesmQRMSGkVb1/3j+skZ6UtW+5u09lHNsj6tQ51s1SPrCBkedbNf0Tp0GbMJDyR4e9T04ZZw=='
PUBLIC_KEY_FILE = '-----BEGIN PUBLIC KEY-----\nMIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQCqGKukO1De7zhZj6+H0qtjTkVxwTCpvKe4eCZ0\nFPqri0cb2JZfXJ/DgYSF6vUpwmJG8wVQZKjeGcjDOL5UlsuusFncCzWBQ7RKNUSesmQRMSGkVb1/\n3j+skZ6UtW+5u09lHNsj6tQ51s1SPrCBkedbNf0Tp0GbMJDyR4e9T04ZZwIDAQAB\n-----END PUBLIC KEY-----'
