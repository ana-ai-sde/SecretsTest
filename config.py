# Configuration files are a really frequent source of secrets
# SECURITY FIX: All hardcoded secrets have been replaced with environment variables
# Use environment variables or a secure secrets management system instead

import os

'''Common Key Types with obvious names'''

# AWS
## AWS Access Key ID
AWS_ACCESS_KEY_ID = os.environ.get('AWS_ACCESS_KEY_ID', '')

## AWS Secret Access Key
AWS_ACCESS_SECRET_KEY = os.environ.get('AWS_ACCESS_SECRET_KEY', '')

## AWS MWS Auth Token
MWS_AUTH_TOKEN = os.environ.get('MWS_AUTH_TOKEN', '')

# Google
## GCP Credentials
GCP_PRIVATE_KEY_ID = os.environ.get('GCP_PRIVATE_KEY_ID', '')
GCP_PRIVATE_KEY = os.environ.get('GCP_PRIVATE_KEY', '')

## Google API Key
GOOGLE_API_KEY = os.environ.get('GOOGLE_API_KEY', '')

## Google Captcha
GOOGLE_CAPTCHA_KEY = os.environ.get('GOOGLE_CAPTCHA_KEY', '')

# Github
## Github Personal Access Token
GITHUB_KEY = os.environ.get('GITHUB_KEY', '')

## Github App
GITHUB_CLIENT_ID = os.environ.get('GITHUB_CLIENT_ID', '')
GITHUB_APP_SECRET = os.environ.get('GITHUB_APP_SECRET', '')

## Github OAuth App
GITHUB_OAUTH_CLIENT_ID = os.environ.get('GITHUB_OAUTH_CLIENT_ID', '')
GITHUB_OAUTH_SECRET = os.environ.get('GITHUB_OAUTH_SECRET', '')

# Slack
## Slack App
SLACK_CLIENT_ID = os.environ.get('SLACK_CLIENT_ID', '')
SLACK_CLIENT_SECRET = os.environ.get('SLACK_CLIENT_SECRET', '')

## Slack Signing Secret
SLACK_SIGNING_SECRET = os.environ.get('SLACK_SIGNING_SECRET', '')

## Slack App token
SLACK_APP_TOKEN = os.environ.get('SLACK_APP_TOKEN', '')

## Slack OAuth Access Token
SLACK_OAUTH_ACCESS_TOKEN = os.environ.get('SLACK_OAUTH_ACCESS_TOKEN', '')

## Slack Webhook
SLACK_WEBHOOK = os.environ.get('SLACK_WEBHOOK', '')

# Stripe
## Stripe Secret Key
STRIPE_SECRET_KEY = os.environ.get('STRIPE_SECRET_KEY', '')

## Stripe Publishable Key
STRIPE_PUBLISHABLE_KEY = os.environ.get('STRIPE_PUBLISHABLE_KEY', '')

## Stripe Restricted Key
STRIPE_RESTRICTED_KEY = os.environ.get('STRIPE_RESTRICTED_KEY', '')

# Facebook
## Access Token
FACEBOOK_ACCESS_TOKEN = os.environ.get('FACEBOOK_ACCESS_TOKEN', '')

# Square
## Square Access Token
SQUARE_ACCESS_TOKEN = os.environ.get('SQUARE_ACCESS_TOKEN', '')

## Square OAuth Secret
SQUARE_OAUTH_SECRET = os.environ.get('SQUARE_OAUTH_SECRET', '')

# Paypal
## Braintree Access Token
PAYPAL_BRAINTREE_ACCESS_TOKEN = os.environ.get('PAYPAL_BRAINTREE_ACCESS_TOKEN', '')

# Twilio
## Twilio API Key
TWILIO_API_KEY = os.environ.get('TWILIO_API_KEY', '')
TWILIO_ACCOUNT_SID = os.environ.get('TWILIO_ACCOUNT_SID', '')
TWILIO_APP_SID = os.environ.get('TWILIO_APP_SID', '')

# Mailgun
## Mailgun API Key
MAILGUN_API_KEY = os.environ.get('MAILGUN_API_KEY', '')

# Okta
## Okta API Key
# TBD


'''Common Key Types with obscure names'''

# AWS
## AWS Access Key ID
VAR_1 = os.environ.get('VAR_1', '')

## AWS Secret Access Key
VAR_2 = os.environ.get('VAR_2', '')

## AWS MWS Auth Token
VAR_3 = os.environ.get('VAR_3', '')

# Google
## GCP Credentials
VAR_4 = os.environ.get('VAR_4', '')
VAR_5 = os.environ.get('VAR_5', '')

## Google API Key
VAR_6 = os.environ.get('VAR_6', '')

## Google Captcha
VAR_7 = os.environ.get('VAR_7', '')

# Github
## Github Personal Access Token
VAR_8 = os.environ.get('VAR_8', '')

## Github App
VAR_9 = os.environ.get('VAR_9', '')
VAR_10 = os.environ.get('VAR_10', '')

## Github OAuth App
VAR_11 = os.environ.get('VAR_11', '')
VAR_12 = os.environ.get('VAR_12', '')

# Slack
## Slack App
VAR_13 = os.environ.get('VAR_13', '')
VAR_14 = os.environ.get('VAR_14', '')

## Slack Signing Secret
VAR_15 = os.environ.get('VAR_15', '')

## Slack App token
VAR_16 = os.environ.get('VAR_16', '')

## Slack OAuth Access Token
VAR_17 = os.environ.get('VAR_17', '')

## Slack Webhook
VAR_18 = os.environ.get('VAR_18', '')

# Stripe
## Stripe Secret Key
VAR_19 = os.environ.get('VAR_19', '')

## Stripe Publishable Key
VAR_20 = os.environ.get('VAR_20', '')

## Stripe Restricted Key
VAR_21 = os.environ.get('VAR_21', '')

# Facebook
## Access Token
VAR_22 = os.environ.get('VAR_22', '')

# Square
## Square Access Token
VAR_23 = os.environ.get('VAR_23', '')

## Square OAuth Secret
VAR_24 = os.environ.get('VAR_24', '')

# Paypal
## Braintree Access Token
VAR_25 = os.environ.get('VAR_25', '')

# Twilio
## Twilio API Key
VAR_26 = os.environ.get('VAR_26', '')
VAR_27 = os.environ.get('VAR_27', '')
VAR_28 = os.environ.get('VAR_28', '')

# Mailgun
## Mailgun API Key
VAR_29 = os.environ.get('VAR_29', '')

'''Generic Credentials with obvious names'''

# Generic db password
DATABASE_PASSWORD = os.environ.get('DATABASE_PASSWORD', '')

# Generic weak redis password
REDIS_PASSWORD = os.environ.get('REDIS_PASSWORD', '')

# Generic weak postgres password
POSTGRES_PASSWORD = os.environ.get('POSTGRES_PASSWORD', '')

# Generic weak password
PASSWORD = os.environ.get('PASSWORD', '')

# Generic application secret
APP_SECRET = os.environ.get('APP_SECRET', '')

# Generic api key
API_KEY = os.environ.get('API_KEY', '')

# Generic api key
APIKEY = os.environ.get('APIKEY', '')

# Generic api key
ACCESS_TOKEN = os.environ.get('ACCESS_TOKEN', '')

'''Generic Credentials with obscure names that flow into password sinks'''

# Generic password
SOURCE_1 = os.environ.get('SOURCE_1', '')

# Generic weak password
SOURCE_2 = os.environ.get('SOURCE_2', '')

# Generic weak password
SOURCE_3 = os.environ.get('SOURCE_3', '')

# Generic app secret
SOURCE_4 = os.environ.get('SOURCE_4', '')

# Generic api key
SOURCE_5 = os.environ.get('SOURCE_5', '')

# Generic api key
SOURCE_6 = os.environ.get('SOURCE_6', '')

# Generic api key
SOURCE_7 = os.environ.get('SOURCE_7', '')


'''False Positives'''

# Github Hashes

## Obvious name
GITHUB_COMMIT_SHA_HASH = '120ba2f7db8affd023e83964e5d8afbd10d20fe8'

## Less obvious name
COMMIT_SHA = '637831c685a5f906c65d6af8389e7988619a3514'

## Obscure name
LATEST = '699865bd61fda628b0bea3080ae73d5f11572a74'

# Public Keys

## SSH RSA public key
PUBLIC_KEY_SSH = 'AAAAB3NzaC1yc2EAAAADAQABAAAAgQCqGKukO1De7zhZj6+H0qtjTkVxwTCpvKe4eCZ0FPqri0cb2JZfXJ/DgYSF6vUpwmJG8wVQZKjeGcjDOL5UlsuusFncCzWBQ7RKNUSesmQRMSGkVb1/3j+skZ6UtW+5u09lHNsj6tQ51s1SPrCBkedbNf0Tp0GbMJDyR4e9T04ZZw=='

## Public key file
PUBLIC_KEY_FILE = '-----BEGIN PUBLIC KEY-----\nMIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQCqGKukO1De7zhZj6+H0qtjTkVxwTCpvKe4eCZ0\nFPqri0cb2JZfXJ/DgYSF6vUpwmJG8wVQZKjeGcjDOL5UlsuusFncCzWBQ7RKNUSesmQRMSGkVb1/\n3j+skZ6UtW+5u09lHNsj6tQ51s1SPrCBkedbNf0Tp0GbMJDyR4e9T04ZZwIDAQAB\n-----END PUBLIC KEY-----'
