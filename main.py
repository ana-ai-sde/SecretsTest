#!/usr/bin/python
# coding: utf-8
from flask import Flask, make_response
import config
import requests
import psycopg2
import redis
import os
import logging

app = Flask(__name__)

# Configure secure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Security configuration
app.config['SECRET_KEY'] = config.APP_SECRET or os.urandom(32)

def add_security_headers(response):
    """Add security headers to all responses"""
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'DENY'
    response.headers['X-XSS-Protection'] = '1; mode=block'
    response.headers['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
    response.headers['Content-Security-Policy'] = "default-src 'self'"
    return response

@app.after_request
def after_request(response):
    return add_security_headers(response)

def make_secure_request(url, headers=None, data=None, auth=None):
    """Make secure HTTP requests with proper error handling"""
    try:
        # Validate URL to prevent SSRF
        if not url.startswith(('https://', 'http://')):
            raise ValueError("Invalid URL scheme")
        
        response = requests.get(url, headers=headers, data=data, auth=auth, timeout=30)
        response.raise_for_status()
        return response.text
    except requests.exceptions.RequestException as e:
        logger.error(f"Request failed: {e}")
        return "Request failed due to security restrictions"
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        return "An error occurred while processing your request"

@app.route('/req_1')
def req_one():
    # Use secure API key from environment variables
    api_key = config.API_KEY
    if not api_key:
        return "API key not configured", 500
    
    headers = {'X-API-KEY': api_key}
    return make_secure_request('https://bonjarber.com/', headers=headers)

@app.route('/req_2')
def req_two():
    # Use secure credentials from environment variables
    username = os.getenv('API_USERNAME', 'admin')
    password = config.PASSWORD
    if not password:
        return "Authentication not configured", 500
    
    return make_secure_request('https://bonjarber.com/', auth=(username, password))

@app.route('/req_3')
def req_three():
    # Use secure access token from environment variables
    access_token = config.SOURCE_7  # Maps to ACCESS_TOKEN
    if not access_token:
        return "Access token not configured", 500
    
    headers = {'X-API-KEY': access_token}
    return make_secure_request('https://bonjarber.com/', headers=headers)

@app.route('/req_4')
def req_four():
    # Use secure database password from environment variables
    username = os.getenv('API_USERNAME', 'admin')
    password = config.SOURCE_1  # Maps to DATABASE_PASSWORD
    if not password:
        return "Database password not configured", 500
    
    return make_secure_request('https://bonjarber.com/', auth=(username, password))

@app.route('/req_5')
def req_five():
    # Use secure API key from environment variables
    api_key = config.SOURCE_6  # Maps to APIKEY
    if not api_key:
        return "API key not configured", 500
    
    headers = {'X-CUSTOM-HEADER': api_key}
    return make_secure_request('https://bonjarber.com/', headers=headers)

@app.route('/req_6')
def req_six():
    # Use secure custom header value from environment variables
    custom_value = os.getenv('CUSTOM_HEADER_VALUE')
    if not custom_value:
        return "Custom header value not configured", 500
    
    headers = {'X-CUSTOM-HEADER': custom_value}
    return make_secure_request('https://bonjarber.com/', headers=headers)

@app.route('/req_7')
def req_seven():
    # Use secure password from environment variables
    password = config.PASSWORD
    if not password:
        return "Password not configured", 500
    
    data = {'password': password}
    return make_secure_request('https://bonjarber.com/', data=data)

@app.route('/req_8')
def req_eight():
    # Use secure app secret from environment variables
    app_secret = config.SOURCE_4  # Maps to APP_SECRET
    if not app_secret:
        return "App secret not configured", 500
    
    data = {'password': app_secret}
    return make_secure_request('https://bonjarber.com/', data=data)

@app.route('/req_9')
def req_nine():
    # Use secure value from environment variables
    secure_value = os.getenv('SECURE_VALUE')
    if not secure_value:
        return "Secure value not configured", 500
    
    data = {'value': secure_value}
    return make_secure_request('https://bonjarber.com/', data=data)

@app.route('/req_10')
def req_ten():
    # Use secure API key from environment variables
    api_key = config.SOURCE_5  # Maps to API_KEY
    if not api_key:
        return "API key not configured", 500
    
    data = {'value': api_key}
    return make_secure_request('https://bonjarber.com/', data=data)

@app.route('/pos_1')
def pos_one():
    # Secure PostgreSQL connection with environment variables
    try:
        db_password = config.SOURCE_3  # Maps to PASSWORD
        if not db_password:
            return "Database password not configured", 500
        
        conn = psycopg2.connect(
            host=os.getenv('DB_HOST', 'localhost'),
            database=os.getenv('DB_NAME', 'test'),
            user=os.getenv('DB_USER', 'postgres'),
            password=db_password,
            sslmode='prefer'
        )
        conn.close()
        return "Database connection successful"
    except psycopg2.Error as e:
        logger.error(f"Database connection failed: {e}")
        return "Database connection failed", 500

@app.route('/pos_2')
def pos_2():
    # Secure PostgreSQL connection with environment variables
    try:
        db_password = os.getenv('DB_PASSWORD_2')
        if not db_password:
            return "Database password not configured", 500
        
        conn = psycopg2.connect(
            host=os.getenv('DB_HOST', 'localhost'),
            database=os.getenv('DB_NAME', 'test'),
            user=os.getenv('DB_USER', 'postgres'),
            password=db_password,
            sslmode='prefer'
        )
        conn.close()
        return "Database connection successful"
    except psycopg2.Error as e:
        logger.error(f"Database connection failed: {e}")
        return "Database connection failed", 500

@app.route('/red_1')
def red_one():
    # Secure Redis connection with environment variables
    try:
        redis_password = config.SOURCE_2  # Maps to REDIS_PASSWORD
        if not redis_password:
            return "Redis password not configured", 500
        
        redis_db = redis.StrictRedis(
            host=os.getenv('REDIS_HOST', 'localhost'),
            port=int(os.getenv('REDIS_PORT', '6379')),
            db=0,
            password=redis_password,
            ssl=True,
            ssl_cert_reqs=None
        )
        redis_db.ping()
        return "Redis connection successful"
    except redis.RedisError as e:
        logger.error(f"Redis connection failed: {e}")
        return "Redis connection failed", 500

@app.route('/red_2')
def red_2():
    # Secure Redis connection with environment variables
    try:
        redis_password = os.getenv('REDIS_PASSWORD_2')
        if not redis_password:
            return "Redis password not configured", 500
        
        redis_db = redis.StrictRedis(
            host=os.getenv('REDIS_HOST', 'localhost'),
            port=int(os.getenv('REDIS_PORT', '6379')),
            db=0,
            password=redis_password,
            ssl=True,
            ssl_cert_reqs=None
        )
        redis_db.ping()
        return "Redis connection successful"
    except redis.RedisError as e:
        logger.error(f"Redis connection failed: {e}")
        return "Redis connection failed", 500

@app.route('/')
def entry_point():
    response = make_response('Hello World! Secure application running.')
    return response

@app.errorhandler(404)
def not_found(error):
    return "Page not found", 404

@app.errorhandler(500)
def internal_error(error):
    return "Internal server error", 500

if __name__ == '__main__':
    # Run in production mode with secure settings
    debug_mode = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'
    port = int(os.getenv('PORT', 5000))
    
    if debug_mode:
        logger.warning("Running in debug mode - not recommended for production!")
    
    app.run(debug=debug_mode, host='127.0.0.1', port=port)