# SECURE CONFIGURATION FILE
# This file has been updated to remove all hardcoded secrets and credentials

import os
import logging

# Set up logging for configuration warnings
logger = logging.getLogger(__name__)

def get_env_variable(var_name, default=None, required=True):
    """
    Safely retrieve environment variables with logging
    """
    value = os.environ.get(var_name, default)
    if required and not value:
        logger.error(f"Required environment variable {var_name} is not set")
        raise ValueError(f"Required environment variable {var_name} is not set")
    return value

# SECURITY NOTICE:
# All secrets, API keys, passwords, and credentials have been removed from this file.
# Use environment variables instead for all sensitive configuration.

'''
ENVIRONMENT VARIABLES SETUP GUIDE:

For secure operation, set the following environment variables:

# AWS Configuration
export AWS_ACCESS_KEY_ID="your_aws_access_key"
export AWS_SECRET_ACCESS_KEY="your_aws_secret_key"
export AWS_MWS_AUTH_TOKEN="your_mws_token"

# Google Configuration  
export GCP_PRIVATE_KEY_ID="your_gcp_key_id"
export GCP_PRIVATE_KEY="your_gcp_private_key"
export GOOGLE_API_KEY="your_google_api_key"
export GOOGLE_CAPTCHA_KEY="your_google_captcha_key"

# GitHub Configuration
export GITHUB_TOKEN="your_github_token"
export GITHUB_CLIENT_ID="your_github_client_id" 
export GITHUB_CLIENT_SECRET="your_github_client_secret"

# Slack Configuration
export SLACK_CLIENT_ID="your_slack_client_id"
export SLACK_CLIENT_SECRET="your_slack_client_secret"
export SLACK_SIGNING_SECRET="your_slack_signing_secret"
export SLACK_BOT_TOKEN="your_slack_bot_token"
export SLACK_WEBHOOK_URL="your_slack_webhook_url"

# Stripe Configuration
export STRIPE_SECRET_KEY="your_stripe_secret_key"
export STRIPE_PUBLISHABLE_KEY="your_stripe_publishable_key"

# Database Configuration
export DATABASE_URL="your_database_url"
export POSTGRES_PASSWORD="your_postgres_password"
export REDIS_PASSWORD="your_redis_password"

# Application Configuration
export APP_SECRET_KEY="your_app_secret_key"
export API_KEY="your_api_key"

# Other Service Configuration
export FACEBOOK_ACCESS_TOKEN="your_facebook_token"
export SQUARE_ACCESS_TOKEN="your_square_token"
export PAYPAL_CLIENT_ID="your_paypal_client_id"
export TWILIO_API_KEY="your_twilio_api_key"
export MAILGUN_API_KEY="your_mailgun_api_key"
'''

# Safe configuration values that can be hardcoded (non-sensitive)

# Application settings
APP_NAME = "Flask Security Demo"
APP_VERSION = "1.0.0"

# GitHub commit hashes (public information - safe to hardcode)
GITHUB_COMMIT_SHA_HASH = '120ba2f7db8affd023e83964e5d8afbd10d20fe8'
COMMIT_SHA = '637831c685a5f906c65d6af8389e7988619a3514' 
LATEST = '699865bd61fda628b0bea3080ae73d5f11572a74'

# Public keys (safe to hardcode as they are public by nature)
PUBLIC_KEY_SSH = 'AAAAB3NzaC1yc2EAAAADAQABAAAAgQCqGKukO1De7zhZj6+H0qtjTkVxwTCpvKe4eCZ0FPqri0cb2JZfXJ/DgYSF6vUpwmJG8wVQZKjeGcjDOL5UlsuusFncCzWBQ7RKNUSesmQRMSGkVb1/3j+skZ6UtW+5u09lHNsj6tQ51s1SPrCBkedbNf0Tp0GbMJDyR4e9T04ZZw=='

PUBLIC_KEY_FILE = '''-----BEGIN PUBLIC KEY-----
MIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQCqGKukO1De7zhZj6+H0qtjTkVxwTCpvKe4eCZ0
FPqri0cb2JZfXJ/DgYSF6vUpwmJG8wVQZKjeGcjDOL5UlsuusFncCzWBQ7RKNUSesmQRMSGkVb1/
3j+skZ6UtW+5u09lHNsj6tQ51s1SPrCBkedbNf0Tp0GbMJDyR4e9T04ZZwIDAQAB
-----END PUBLIC KEY-----'''

# DEPRECATED: The following variables are no longer used
# They have been replaced with secure environment variable access
# Do not use these in your application code

# Legacy variable mappings for backward compatibility
# These now throw errors if accessed to enforce security

class SecureConfig:
    """
    Secure configuration class that prevents access to hardcoded secrets
    """
    
    def __getattr__(self, name):
        # List of deprecated secret variables
        deprecated_secrets = [
            'AWS_ACCESS_KEY_ID', 'AWS_ACCESS_SECRET_KEY', 'MWS_AUTH_TOKEN',
            'GCP_PRIVATE_KEY_ID', 'GCP_PRIVATE_KEY', 'GOOGLE_API_KEY', 'GOOGLE_CAPTCHA_KEY',
            'GITHUB_KEY', 'GITHUB_CLIENT_ID', 'GITHUB_APP_SECRET', 'GITHUB_OAUTH_CLIENT_ID', 'GITHUB_OAUTH_SECRET',
            'SLACK_CLIENT_ID', 'SLACK_CLIENT_SECRET', 'SLACK_SIGNING_SECRET', 'SLACK_APP_TOKEN',
            'SLACK_OAUTH_ACCESS_TOKEN', 'SLACK_WEBHOOK', 'STRIPE_SECRET_KEY', 'STRIPE_PUBLISHABLE_KEY',
            'STRIPE_RESTRICTED_KEY', 'FACEBOOK_ACCESS_TOKEN', 'SQUARE_ACCESS_TOKEN', 'SQUARE_OAUTH_SECRET',
            'PAYPAL_BRAINTREE_ACCESS_TOKEN', 'TWILIO_API_KEY', 'TWILIO_ACCOUNT_SID', 'TWILIO_APP_SID',
            'MAILGUN_API_KEY', 'DATABASE_PASSWORD', 'REDIS_PASSWORD', 'POSTGRES_PASSWORD',
            'PASSWORD', 'APP_SECRET', 'API_KEY', 'APIKEY', 'ACCESS_TOKEN',
            'SOURCE_1', 'SOURCE_2', 'SOURCE_3', 'SOURCE_4', 'SOURCE_5', 'SOURCE_6', 'SOURCE_7',
            'VAR_1', 'VAR_2', 'VAR_3', 'VAR_4', 'VAR_5', 'VAR_6', 'VAR_7', 'VAR_8', 'VAR_9', 'VAR_10',
            'VAR_11', 'VAR_12', 'VAR_13', 'VAR_14', 'VAR_15', 'VAR_16', 'VAR_17', 'VAR_18', 'VAR_19',
            'VAR_20', 'VAR_21', 'VAR_22', 'VAR_23', 'VAR_24', 'VAR_25', 'VAR_26', 'VAR_27', 'VAR_28', 'VAR_29'
        ]
        
        if name in deprecated_secrets:
            raise AttributeError(
                f"Access to hardcoded secret '{name}' is prohibited for security reasons. "
                f"Use environment variables instead: os.environ.get('{name}')"
            )
        
        raise AttributeError(f"'{self.__class__.__name__}' object has no attribute '{name}'")

# Create a secure config instance
config = SecureConfig()

# Backwards compatibility warning
def __getattr__(name):
    return getattr(config, name)
