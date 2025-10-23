# Secure Configuration Management
import os
from typing import Optional
from dotenv import load_dotenv

# Load environment variables from .env file if present
load_dotenv()

def get_env_variable(var_name: str, default: Optional[str] = None) -> str:
    """
    Get environment variable with optional default value.
    Logs warning if sensitive variable is not set.
    """
    value = os.getenv(var_name, default)
    if not value and var_name in SENSITIVE_VARS:
        print(f"WARNING: Sensitive environment variable {var_name} is not set!")
    return value or ""

# List of sensitive variables that should always be set
SENSITIVE_VARS = {
    'AWS_ACCESS_KEY_ID', 'AWS_ACCESS_SECRET_KEY', 'MWS_AUTH_TOKEN',
    'GCP_PRIVATE_KEY_ID', 'GCP_PRIVATE_KEY', 'GOOGLE_API_KEY',
    'GITHUB_KEY', 'GITHUB_APP_SECRET', 'SLACK_CLIENT_SECRET',
    'STRIPE_SECRET_KEY', 'DATABASE_PASSWORD', 'APP_SECRET', 'API_KEY'
}

# AWS Credentials - Retrieved from environment variables
AWS_ACCESS_KEY_ID = get_env_variable('AWS_ACCESS_KEY_ID')
AWS_ACCESS_SECRET_KEY = get_env_variable('AWS_ACCESS_SECRET_KEY')
MWS_AUTH_TOKEN = get_env_variable('MWS_AUTH_TOKEN')

# Google Credentials - Retrieved from environment variables
GCP_PRIVATE_KEY_ID = get_env_variable('GCP_PRIVATE_KEY_ID')
GCP_PRIVATE_KEY = get_env_variable('GCP_PRIVATE_KEY')
GOOGLE_API_KEY = get_env_variable('GOOGLE_API_KEY')
GOOGLE_CAPTCHA_KEY = get_env_variable('GOOGLE_CAPTCHA_KEY')

# GitHub Credentials - Retrieved from environment variables
GITHUB_KEY = get_env_variable('GITHUB_KEY')
GITHUB_CLIENT_ID = get_env_variable('GITHUB_CLIENT_ID')
GITHUB_APP_SECRET = get_env_variable('GITHUB_APP_SECRET')
GITHUB_OAUTH_CLIENT_ID = get_env_variable('GITHUB_OAUTH_CLIENT_ID')
GITHUB_OAUTH_SECRET = get_env_variable('GITHUB_OAUTH_SECRET')

# Slack Credentials - Retrieved from environment variables
SLACK_CLIENT_ID = get_env_variable('SLACK_CLIENT_ID')
SLACK_CLIENT_SECRET = get_env_variable('SLACK_CLIENT_SECRET')
SLACK_SIGNING_SECRET = get_env_variable('SLACK_SIGNING_SECRET')
SLACK_APP_TOKEN = get_env_variable('SLACK_APP_TOKEN')
SLACK_OAUTH_ACCESS_TOKEN = get_env_variable('SLACK_OAUTH_ACCESS_TOKEN')
SLACK_WEBHOOK = get_env_variable('SLACK_WEBHOOK')

# Stripe Credentials - Retrieved from environment variables
STRIPE_SECRET_KEY = get_env_variable('STRIPE_SECRET_KEY')
STRIPE_PUBLISHABLE_KEY = get_env_variable('STRIPE_PUBLISHABLE_KEY')
STRIPE_RESTRICTED_KEY = get_env_variable('STRIPE_RESTRICTED_KEY')

# Facebook Credentials - Retrieved from environment variables
FACEBOOK_ACCESS_TOKEN = get_env_variable('FACEBOOK_ACCESS_TOKEN')

# Square Credentials - Retrieved from environment variables
SQUARE_ACCESS_TOKEN = get_env_variable('SQUARE_ACCESS_TOKEN')
SQUARE_OAUTH_SECRET = get_env_variable('SQUARE_OAUTH_SECRET')

# PayPal Credentials - Retrieved from environment variables
PAYPAL_BRAINTREE_ACCESS_TOKEN = get_env_variable('PAYPAL_BRAINTREE_ACCESS_TOKEN')

# Twilio Credentials - Retrieved from environment variables
TWILIO_API_KEY = get_env_variable('TWILIO_API_KEY')
TWILIO_ACCOUNT_SID = get_env_variable('TWILIO_ACCOUNT_SID')
TWILIO_APP_SID = get_env_variable('TWILIO_APP_SID')

# Mailgun Credentials - Retrieved from environment variables
MAILGUN_API_KEY = get_env_variable('MAILGUN_API_KEY')

# Database Credentials - Retrieved from environment variables
DATABASE_PASSWORD = get_env_variable('DATABASE_PASSWORD')
REDIS_PASSWORD = get_env_variable('REDIS_PASSWORD', 'defaultredispass')
POSTGRES_PASSWORD = get_env_variable('POSTGRES_PASSWORD', 'defaultpostgrespass')

# Application Security - Retrieved from environment variables
PASSWORD = get_env_variable('PASSWORD', 'changeme123!')
APP_SECRET = get_env_variable('APP_SECRET')
API_KEY = get_env_variable('API_KEY')
APIKEY = get_env_variable('APIKEY')
ACCESS_TOKEN = get_env_variable('ACCESS_TOKEN')

# Legacy variable mappings for backward compatibility
# These map to environment variables to maintain API compatibility
SOURCE_1 = DATABASE_PASSWORD
SOURCE_2 = REDIS_PASSWORD
SOURCE_3 = PASSWORD
SOURCE_4 = APP_SECRET
SOURCE_5 = API_KEY
SOURCE_6 = APIKEY
SOURCE_7 = ACCESS_TOKEN

# Public information that can remain hardcoded (non-sensitive)
# GitHub Hashes - These are public commit hashes, safe to keep
GITHUB_COMMIT_SHA_HASH = '120ba2f7db8affd023e83964e5d8afbd10d20fe8'
COMMIT_SHA = '637831c685a5f906c65d6af8389e7988619a3514'
LATEST = '699865bd61fda628b0bea3080ae73d5f11572a74'

# Public Keys - These are public keys, safe to keep
PUBLIC_KEY_SSH = 'AAAAB3NzaC1yc2EAAAADAQABAAAAgQCqGKukO1De7zhZj6+H0qtjTkVxwTCpvKe4eCZ0FPqri0cb2JZfXJ/DgYSF6vUpwmJG8wVQZKjeGcjDOL5UlsuusFncCzWBQ7RKNUSesmQRMSGkVb1/3j+skZ6UtW+5u09lHNsj6tQ51s1SPrCBkedbNf0Tp0GbMJDyR4e9T04ZZw=='
PUBLIC_KEY_FILE = '-----BEGIN PUBLIC KEY-----\nMIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQCqGKukO1De7zhZj6+H0qtjTkVxwTCpvKe4eCZ0\nFPqri0cb2JZfXJ/DgYSF6vUpwmJG8wVQZKjeGcjDOL5UlsuusFncCzWBQ7RKNUSesmQRMSGkVb1/\n3j+skZ6UtW+5u09lHNsj6tQ51s1SPrCBkedbNf0Tp0GbMJDyR4e9T04ZZwIDAQAB\n-----END PUBLIC KEY-----'
