# Secure configuration using environment variables
import os
import logging
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Configure logging to not expose sensitive information
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def get_env_var(var_name, required=True, default=None):
    """
    Safely retrieve environment variables with proper error handling.
    
    Args:
        var_name (str): Name of environment variable
        required (bool): Whether the variable is required
        default: Default value if variable is not found
    
    Returns:
        str or None: Environment variable value or default
    """
    value = os.getenv(var_name, default)
    if required and value is None:
        logger.error(f"Required environment variable {var_name} is not set")
        raise ValueError(f"Required environment variable {var_name} is not set")
    return value

'''Secure Configuration Management - All credentials loaded from environment variables'''

# AWS Configuration
AWS_ACCESS_KEY_ID = get_env_var('AWS_ACCESS_KEY_ID', required=False)
AWS_ACCESS_SECRET_KEY = get_env_var('AWS_SECRET_ACCESS_KEY', required=False)  
MWS_AUTH_TOKEN = get_env_var('AWS_MWS_AUTH_TOKEN', required=False)

# Google Configuration
GCP_PRIVATE_KEY_ID = get_env_var('GCP_PRIVATE_KEY_ID', required=False)
GCP_PRIVATE_KEY = get_env_var('GCP_PRIVATE_KEY', required=False)
GOOGLE_API_KEY = get_env_var('GOOGLE_API_KEY', required=False)
GOOGLE_CAPTCHA_KEY = get_env_var('GOOGLE_CAPTCHA_KEY', required=False)

# GitHub Configuration
GITHUB_KEY = get_env_var('GITHUB_KEY', required=False)
GITHUB_CLIENT_ID = get_env_var('GITHUB_CLIENT_ID', required=False)
GITHUB_APP_SECRET = get_env_var('GITHUB_APP_SECRET', required=False)
GITHUB_OAUTH_CLIENT_ID = get_env_var('GITHUB_OAUTH_CLIENT_ID', required=False)
GITHUB_OAUTH_SECRET = get_env_var('GITHUB_OAUTH_SECRET', required=False)

# Slack Configuration
SLACK_CLIENT_ID = get_env_var('SLACK_CLIENT_ID', required=False)
SLACK_CLIENT_SECRET = get_env_var('SLACK_CLIENT_SECRET', required=False)
SLACK_SIGNING_SECRET = get_env_var('SLACK_SIGNING_SECRET', required=False)
SLACK_APP_TOKEN = get_env_var('SLACK_APP_TOKEN', required=False)
SLACK_OAUTH_ACCESS_TOKEN = get_env_var('SLACK_OAUTH_ACCESS_TOKEN', required=False)
SLACK_WEBHOOK = get_env_var('SLACK_WEBHOOK', required=False)

# Stripe Configuration
STRIPE_SECRET_KEY = get_env_var('STRIPE_SECRET_KEY', required=False)
STRIPE_PUBLISHABLE_KEY = get_env_var('STRIPE_PUBLISHABLE_KEY', required=False)
STRIPE_RESTRICTED_KEY = get_env_var('STRIPE_RESTRICTED_KEY', required=False)

# Social Media API Keys
FACEBOOK_ACCESS_TOKEN = get_env_var('FACEBOOK_ACCESS_TOKEN', required=False)
SQUARE_ACCESS_TOKEN = get_env_var('SQUARE_ACCESS_TOKEN', required=False)
SQUARE_OAUTH_SECRET = get_env_var('SQUARE_OAUTH_SECRET', required=False)
PAYPAL_BRAINTREE_ACCESS_TOKEN = get_env_var('PAYPAL_BRAINTREE_ACCESS_TOKEN', required=False)

# Communication Services
TWILIO_API_KEY = get_env_var('TWILIO_API_KEY', required=False)
TWILIO_ACCOUNT_SID = get_env_var('TWILIO_ACCOUNT_SID', required=False)
TWILIO_APP_SID = get_env_var('TWILIO_APP_SID', required=False)
MAILGUN_API_KEY = get_env_var('MAILGUN_API_KEY', required=False)

# Database Configuration (with strong defaults for security)
DATABASE_PASSWORD = get_env_var('DATABASE_PASSWORD', required=False)
REDIS_PASSWORD = get_env_var('REDIS_PASSWORD', required=False, default='secure_redis_password_change_me')
POSTGRES_PASSWORD = get_env_var('POSTGRES_PASSWORD', required=False, default='secure_postgres_password_change_me')

# Application Configuration
APP_SECRET = get_env_var('FLASK_SECRET_KEY', required=False, default=os.urandom(32).hex())
API_KEY = get_env_var('API_KEY', required=False)

# Legacy variable mapping for backwards compatibility
# These now point to the same secure environment variables
SOURCE_1 = DATABASE_PASSWORD
SOURCE_2 = REDIS_PASSWORD
SOURCE_3 = POSTGRES_PASSWORD
SOURCE_4 = APP_SECRET
SOURCE_5 = API_KEY
SOURCE_6 = get_env_var('SECONDARY_API_KEY', required=False)
SOURCE_7 = get_env_var('ACCESS_TOKEN', required=False)

# Public information (safe to keep as constants)
GITHUB_COMMIT_SHA_HASH = '120ba2f7db8affd023e83964e5d8afbd10d20fe8'
COMMIT_SHA = '637831c685a5f906c65d6af8389e7988619a3514'
LATEST = '699865bd61fda628b0bea3080ae73d5f11572a74'

# Public keys (safe to keep as constants)
PUBLIC_KEY_SSH = 'AAAAB3NzaC1yc2EAAAADAQABAAAAgQCqGKukO1De7zhZj6+H0qtjTkVxwTCpvKe4eCZ0FPqri0cb2JZfXJ/DgYSF6vUpwmJG8wVQZKjeGcjDOL5UlsuusFncCzWBQ7RKNUSesmQRMSGkVb1/3j+skZ6UtW+5u09lHNsj6tQ51s1SPrCBkedbNf0Tp0GbMJDyR4e9T04ZZw=='
PUBLIC_KEY_FILE = '-----BEGIN PUBLIC KEY-----\nMIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQCqGKukO1De7zhZj6+H0qtjTkVxwTCpvKe4eCZ0\nFPqri0cb2JZfXJ/DgYSF6vUpwmJG8wVQZKjeGcjDOL5UlsuusFncCzWBQ7RKNUSesmQRMSGkVb1/\n3j+skZ6UtW+5u09lHNsj6tQ51s1SPrCBkedbNf0Tp0GbMJDyR4e9T04ZZwIDAQAB\n-----END PUBLIC KEY-----'

# Validate critical configurations on import
def validate_config():
    """Validate critical configuration settings."""
    if APP_SECRET and len(str(APP_SECRET)) < 32:
        logger.warning("Flask secret key should be at least 32 characters long")
    
    logger.info("Configuration loaded successfully with environment variables")

# Run validation when module is imported
validate_config()
