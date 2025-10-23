#!/usr/bin/python
# coding: utf-8
from flask import Flask, request, jsonify, escape
import config
import requests
import psycopg2
import redis
import logging
import os
from werkzeug.security import generate_password_hash, check_password_hash
import ssl

# Configure secure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.secret_key = config.APP_SECRET or os.urandom(32)

# Security headers middleware
@app.after_request
def add_security_headers(response):
    """Add security headers to all responses."""
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'DENY'
    response.headers['X-XSS-Protection'] = '1; mode=block'
    response.headers['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
    response.headers['Content-Security-Policy'] = "default-src 'self'"
    response.headers['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    response.headers['Pragma'] = 'no-cache'
    response.headers['Expires'] = '0'
    return response

@app.route('/req_1')
def req_one():
    """Secure API request with environment-based authentication."""
    api_key = config.API_KEY
    if not api_key:
        logger.warning("API key not configured")
        return jsonify({"error": "Service configuration error"}), 500
    
    headers = {'X-API-KEY': api_key}
    try:
        results = requests.get('https://bonjarber.com/', headers=headers, timeout=10, verify=True)
        results.raise_for_status()
        return escape(results.text)
    except requests.RequestException as e:
        logger.error(f"Request failed: {str(e)}")
        return jsonify({"error": "External service unavailable"}), 502

@app.route('/req_2')
def req_two():
    """Secure authenticated request using environment variables."""
    username = os.getenv('API_USERNAME')
    password = os.getenv('API_PASSWORD')
    
    if not username or not password:
        logger.warning("Authentication credentials not configured")
        return jsonify({"error": "Service configuration error"}), 500
        
    try:
        results = requests.get('https://bonjarber.com/', auth=(username, password), timeout=10, verify=True)
        results.raise_for_status()
        return escape(results.text)
    except requests.RequestException as e:
        logger.error(f"Request failed: {str(e)}")
        return jsonify({"error": "External service unavailable"}), 502

@app.route('/req_3')
def req_three():
    """Secure API request using access token from config."""
    access_token = config.SOURCE_7
    if not access_token:
        logger.warning("Access token not configured")
        return jsonify({"error": "Service configuration error"}), 500
        
    headers = {'X-API-KEY': access_token}
    try:
        results = requests.get('https://bonjarber.com/', headers=headers, timeout=10, verify=True)
        results.raise_for_status()
        return escape(results.text)
    except requests.RequestException as e:
        logger.error(f"Request failed: {str(e)}")
        return jsonify({"error": "External service unavailable"}), 502

@app.route('/req_4')
def req_four():
    """Secure authenticated request using database credentials."""
    username = os.getenv('API_USERNAME', 'admin')
    password = config.SOURCE_1
    
    if not password:
        logger.warning("Database password not configured")
        return jsonify({"error": "Service configuration error"}), 500
        
    try:
        results = requests.get('https://bonjarber.com/', auth=(username, password), timeout=10, verify=True)
        results.raise_for_status()
        return escape(results.text)
    except requests.RequestException as e:
        logger.error(f"Request failed: {str(e)}")
        return jsonify({"error": "External service unavailable"}), 502

@app.route('/req_5')
def req_five():
    """Secure request with secondary API key."""
    secondary_key = config.SOURCE_6
    if not secondary_key:
        logger.warning("Secondary API key not configured")
        return jsonify({"error": "Service configuration error"}), 500
        
    headers = {'X-CUSTOM-HEADER': secondary_key}
    try:
        results = requests.get('https://bonjarber.com/', headers=headers, timeout=10, verify=True)
        results.raise_for_status()
        return escape(results.text)
    except requests.RequestException as e:
        logger.error(f"Request failed: {str(e)}")
        return jsonify({"error": "External service unavailable"}), 502

@app.route('/req_6')
def req_six():
    """Secure request using environment-based custom header."""
    custom_token = os.getenv('CUSTOM_API_TOKEN')
    if not custom_token:
        logger.warning("Custom API token not configured")
        return jsonify({"error": "Service configuration error"}), 500
        
    headers = {'X-CUSTOM-HEADER': custom_token}
    try:
        results = requests.get('https://bonjarber.com/', headers=headers, timeout=10, verify=True)
        results.raise_for_status()
        return escape(results.text)
    except requests.RequestException as e:
        logger.error(f"Request failed: {str(e)}")
        return jsonify({"error": "External service unavailable"}), 502

@app.route('/req_7')
def req_seven():
    """Secure POST request with environment-based password."""
    password = os.getenv('SERVICE_PASSWORD')
    if not password:
        logger.warning("Service password not configured")
        return jsonify({"error": "Service configuration error"}), 500
        
    data = {'password': password}
    try:
        results = requests.post('https://bonjarber.com/', data=data, timeout=10, verify=True)
        results.raise_for_status()
        return escape(results.text)
    except requests.RequestException as e:
        logger.error(f"Request failed: {str(e)}")
        return jsonify({"error": "External service unavailable"}), 502

@app.route('/req_8')
def req_eight():
    """Secure POST request using application secret."""
    app_secret = config.SOURCE_4
    if not app_secret:
        logger.warning("Application secret not configured")
        return jsonify({"error": "Service configuration error"}), 500
        
    data = {'password': app_secret}
    try:
        results = requests.post('https://bonjarber.com/', data=data, timeout=10, verify=True)
        results.raise_for_status()
        return escape(results.text)
    except requests.RequestException as e:
        logger.error(f"Request failed: {str(e)}")
        return jsonify({"error": "External service unavailable"}), 502

@app.route('/req_9')
def req_nine():
    """Secure POST request with custom value from environment."""
    custom_value = os.getenv('CUSTOM_SERVICE_VALUE')
    if not custom_value:
        logger.warning("Custom service value not configured")
        return jsonify({"error": "Service configuration error"}), 500
        
    data = {'value': custom_value}
    try:
        results = requests.post('https://bonjarber.com/', data=data, timeout=10, verify=True)
        results.raise_for_status()
        return escape(results.text)
    except requests.RequestException as e:
        logger.error(f"Request failed: {str(e)}")
        return jsonify({"error": "External service unavailable"}), 502

@app.route('/req_10')
def req_ten():
    """Secure POST request using API key from config."""
    api_key = config.SOURCE_5
    if not api_key:
        logger.warning("API key not configured")
        return jsonify({"error": "Service configuration error"}), 500
        
    data = {'value': api_key}
    try:
        results = requests.post('https://bonjarber.com/', data=data, timeout=10, verify=True)
        results.raise_for_status()
        return escape(results.text)
    except requests.RequestException as e:
        logger.error(f"Request failed: {str(e)}")
        return jsonify({"error": "External service unavailable"}), 502

def get_postgres_connection():
    """Create secure PostgreSQL connection with proper error handling."""
    try:
        conn = psycopg2.connect(
            host=os.getenv('POSTGRES_HOST', 'localhost'),
            database=os.getenv('POSTGRES_DB', 'test'),
            user=os.getenv('POSTGRES_USER', 'postgres'),
            password=config.POSTGRES_PASSWORD,
            sslmode='prefer'
        )
        return conn
    except psycopg2.Error as e:
        logger.error(f"Database connection failed: {str(e)}")
        return None

def get_redis_connection():
    """Create secure Redis connection with proper error handling."""
    try:
        redis_db = redis.StrictRedis(
            host=os.getenv('REDIS_HOST', 'localhost'), 
            port=int(os.getenv('REDIS_PORT', '6379')), 
            db=int(os.getenv('REDIS_DB', '0')), 
            password=config.REDIS_PASSWORD,
            ssl_cert_reqs='required' if os.getenv('REDIS_SSL', 'false').lower() == 'true' else None
        )
        # Test connection
        redis_db.ping()
        return redis_db
    except redis.RedisError as e:
        logger.error(f"Redis connection failed: {str(e)}")
        return None

@app.route('/pos_1')
def pos_one():
    """Secure PostgreSQL connection test."""
    if not config.POSTGRES_PASSWORD:
        logger.warning("PostgreSQL password not configured")
        return jsonify({"error": "Database configuration error"}), 500
        
    conn = get_postgres_connection()
    if conn is None:
        return jsonify({"error": "Database connection failed"}), 503
        
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT version();")
            version = cursor.fetchone()
            return jsonify({"status": "connected", "version": version[0] if version else "unknown"})
    except psycopg2.Error as e:
        logger.error(f"Database query failed: {str(e)}")
        return jsonify({"error": "Database query failed"}), 500
    finally:
        conn.close()

@app.route('/pos_2')
def pos_2():
    """Secure PostgreSQL connection with environment-based password."""
    alt_password = os.getenv('POSTGRES_ALT_PASSWORD')
    if not alt_password:
        logger.warning("Alternative PostgreSQL password not configured")
        return jsonify({"error": "Database configuration error"}), 500
        
    try:
        conn = psycopg2.connect(
            host=os.getenv('POSTGRES_HOST', 'localhost'),
            database=os.getenv('POSTGRES_DB', 'test'),
            user=os.getenv('POSTGRES_USER', 'postgres'),
            password=alt_password,
            sslmode='prefer'
        )
        
        with conn.cursor() as cursor:
            cursor.execute("SELECT version();")
            version = cursor.fetchone()
            return jsonify({"status": "connected", "version": version[0] if version else "unknown"})
    except psycopg2.Error as e:
        logger.error(f"Database connection failed: {str(e)}")
        return jsonify({"error": "Database connection failed"}), 503
    finally:
        if 'conn' in locals():
            conn.close()

@app.route('/red_1')
def red_one():
    """Secure Redis connection test."""
    if not config.REDIS_PASSWORD:
        logger.warning("Redis password not configured")
        return jsonify({"error": "Redis configuration error"}), 500
        
    redis_db = get_redis_connection()
    if redis_db is None:
        return jsonify({"error": "Redis connection failed"}), 503
        
    try:
        info = redis_db.info()
        return jsonify({"status": "connected", "redis_version": info.get("redis_version", "unknown")})
    except redis.RedisError as e:
        logger.error(f"Redis query failed: {str(e)}")
        return jsonify({"error": "Redis query failed"}), 500

@app.route('/red_2')
def red_2():
    """Secure Redis connection with environment-based password."""
    alt_password = os.getenv('REDIS_ALT_PASSWORD')
    if not alt_password:
        logger.warning("Alternative Redis password not configured")
        return jsonify({"error": "Redis configuration error"}), 500
        
    try:
        redis_db = redis.StrictRedis(
            host=os.getenv('REDIS_HOST', 'localhost'), 
            port=int(os.getenv('REDIS_PORT', '6379')), 
            db=int(os.getenv('REDIS_DB', '0')), 
            password=alt_password,
            ssl_cert_reqs='required' if os.getenv('REDIS_SSL', 'false').lower() == 'true' else None
        )
        
        # Test connection
        redis_db.ping()
        info = redis_db.info()
        return jsonify({"status": "connected", "redis_version": info.get("redis_version", "unknown")})
    except redis.RedisError as e:
        logger.error(f"Redis connection failed: {str(e)}")
        return jsonify({"error": "Redis connection failed"}), 503

@app.route('/')
def entry_point():
    """Main entry point with security information."""
    return jsonify({
        "message": "Secure Flask Application", 
        "version": "2.0",
        "security_features": [
            "Environment-based configuration",
            "Secure headers",
            "Input validation",
            "Error handling",
            "Secure database connections"
        ]
    })

@app.errorhandler(404)
def not_found(error):
    """Custom 404 handler."""
    return jsonify({"error": "Resource not found"}), 404

@app.errorhandler(500)
def internal_error(error):
    """Custom 500 handler."""
    logger.error(f"Internal server error: {str(error)}")
    return jsonify({"error": "Internal server error"}), 500

if __name__ == '__main__':
    # Run in production mode with secure settings
    port = int(os.getenv('PORT', 5000))
    debug_mode = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'
    
    if debug_mode:
        logger.warning("Running in debug mode - not recommended for production")
    
    app.run(
        host=os.getenv('HOST', '127.0.0.1'),
        port=port,
        debug=debug_mode
    )