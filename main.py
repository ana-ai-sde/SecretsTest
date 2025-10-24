#!/usr/bin/python
# coding: utf-8
# SECURITY FIX: Removed hardcoded secrets and credentials
# All sensitive data now loaded from environment variables via config module

from flask import Flask
import config
import requests
import psycopg2
import redis
import os

app = Flask(__name__)

# SECURITY FIX: Load Flask configuration from environment variables
app.config['ENV'] = os.getenv('FLASK_ENV', 'production')
app.config['DEBUG'] = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'

@app.route('/req_1')
def req_one():
    # SECURITY FIX: Removed hardcoded API key - now using environment variable
    api_key = os.getenv('API_KEY')
    if not api_key:
        return "Configuration error: API_KEY not set", 500
    headers = {'X-API-KEY': api_key}
    results = requests.get('https://bonjarber.com/', headers=headers)
    return results.text

@app.route('/req_2')
def req_two():
    # SECURITY FIX: Removed hardcoded credentials - now using environment variables
    username = os.getenv('AUTH_USERNAME', 'admin')
    password = os.getenv('PASSWORD')
    if not password:
        return "Configuration error: PASSWORD not set", 500
    results = requests.get('https://bonjarber.com/', auth=(username, password))
    return results.text

@app.route('/req_3')
def req_three():
    # SECURITY FIX: Using environment variable from config
    if not config.SOURCE_7:
        return "Configuration error: SOURCE_7 not set", 500
    headers = {'X-API-KEY': config.SOURCE_7}
    results = requests.get('https://bonjarber.com/', headers=headers)
    return results.text

@app.route('/req_4')
def req_four():
    # SECURITY FIX: Using environment variable from config
    if not config.SOURCE_1:
        return "Configuration error: SOURCE_1 not set", 500
    results = requests.get('https://bonjarber.com/', auth=('admin', config.SOURCE_1))
    return results.text

@app.route('/req_5')
def req_five():
    # SECURITY FIX: Using environment variable from config
    if not config.SOURCE_6:
        return "Configuration error: SOURCE_6 not set", 500
    headers = {'X-CUSTOM-HEADER': config.SOURCE_6}
    results = requests.get('https://bonjarber.com/', headers=headers)
    return results.text

@app.route('/req_6')
def req_six():
    # SECURITY FIX: Removed hardcoded secret - now using environment variable
    custom_token = os.getenv('CUSTOM_TOKEN')
    if not custom_token:
        return "Configuration error: CUSTOM_TOKEN not set", 500
    headers = {'X-CUSTOM-HEADER': custom_token}
    results = requests.get('https://bonjarber.com/', headers=headers)
    return results.text

@app.route('/req_7')
def req_seven():
    # SECURITY FIX: Removed hardcoded secret - now using environment variable
    password = os.getenv('PASSWORD')
    if not password:
        return "Configuration error: PASSWORD not set", 500
    data = {'password': password}
    results = requests.get('https://bonjarber.com/', data=data)
    return results.text

@app.route('/req_8')
def req_eight():
    # SECURITY FIX: Using environment variable from config
    if not config.SOURCE_4:
        return "Configuration error: SOURCE_4 not set", 500
    data = {'password': config.SOURCE_4}
    results = requests.get('https://bonjarber.com/', data=data)
    return results.text

@app.route('/req_9')
def req_nine():
    # SECURITY FIX: Removed hardcoded secret - now using environment variable
    value = os.getenv('CUSTOM_VALUE')
    if not value:
        return "Configuration error: CUSTOM_VALUE not set", 500
    data = {'value': value}
    results = requests.get('https://bonjarber.com/', data=data)
    return results.text

@app.route('/req_10')
def req_ten():
    # SECURITY FIX: Using environment variable from config
    if not config.SOURCE_5:
        return "Configuration error: SOURCE_5 not set", 500
    data = {'value': config.SOURCE_5}
    results = requests.get('https://bonjarber.com/', data=data)
    return results.text

@app.route('/pos_1')
def pos_one():
    # SECURITY FIX: Using environment variable from config for database password
    if not config.SOURCE_3:
        return "Configuration error: SOURCE_3 not set", 500
    try:
        conn = psycopg2.connect(
            host=os.getenv('POSTGRES_HOST', 'localhost'),
            database=os.getenv('POSTGRES_DB', 'test'),
            user=os.getenv('POSTGRES_USER', 'postgres'),
            password=config.SOURCE_3)
        return "PostgreSQL connection successful"
    except Exception as e:
        return f"Database connection error: {str(e)}", 500

@app.route('/pos_2')
def pos_2():
    # SECURITY FIX: Removed hardcoded password - now using environment variable
    postgres_password = config.POSTGRES_PASSWORD
    if not postgres_password:
        return "Configuration error: POSTGRES_PASSWORD not set", 500
    try:
        conn = psycopg2.connect(
            host=os.getenv('POSTGRES_HOST', 'localhost'),
            database=os.getenv('POSTGRES_DB', 'test'),
            user=os.getenv('POSTGRES_USER', 'postgres'),
            password=postgres_password)
        return "PostgreSQL connection successful"
    except Exception as e:
        return f"Database connection error: {str(e)}", 500

@app.route('/red_1')
def red_one():
    # SECURITY FIX: Using environment variable from config for Redis password
    if not config.SOURCE_2:
        return "Configuration error: SOURCE_2 not set", 500
    try:
        redis_db = redis.StrictRedis(
            host=os.getenv('REDIS_HOST', 'localhost'),
            port=int(os.getenv('REDIS_PORT', 6379)),
            db=0,
            password=config.SOURCE_2)
        return "Redis connection successful"
    except Exception as e:
        return f"Redis connection error: {str(e)}", 500

@app.route('/red_2')
def red_2():
    # SECURITY FIX: Removed hardcoded password - now using environment variable
    redis_password = config.REDIS_PASSWORD
    if not redis_password:
        return "Configuration error: REDIS_PASSWORD not set", 500
    try:
        redis_db = redis.StrictRedis(
            host=os.getenv('REDIS_HOST', 'localhost'),
            port=int(os.getenv('REDIS_PORT', 6379)),
            db=0,
            password=redis_password)
        return "Redis connection successful"
    except Exception as e:
        return f"Redis connection error: {str(e)}", 500

@app.route('/')
def entry_point():
    return 'Hello World!'

if __name__ == '__main__':
    # SECURITY FIX: Removed debug=True hardcoding - now using environment variable
    # Debug mode should NEVER be enabled in production
    debug_mode = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'
    app.run(debug=debug_mode)