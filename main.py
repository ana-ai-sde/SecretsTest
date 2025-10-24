#!/usr/bin/python
# coding: utf-8
from flask import Flask
import config
import requests
import psycopg2
import redis
import os

app = Flask(__name__)

# Security: Set secure Flask configuration
app.config['SECRET_KEY'] = os.environ.get('FLASK_SECRET_KEY', os.urandom(32))
app.config['SESSION_COOKIE_SECURE'] = True
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'

@app.route('/req_1')
def req_one():
    # Use environment variable for API secret instead of hardcoding
    api_key = os.environ.get('API_KEY_REQ_1', '')
    if not api_key:
        return 'API key not configured', 500
    headers = {'X-API-KEY': api_key}
    results = requests.get('https://bonjarber.com/', headers=headers)
    return results.text

@app.route('/req_2')
def req_two():
    # Use environment variables for credentials instead of hardcoding
    username = os.environ.get('REQ_2_USERNAME', '')
    password = os.environ.get('REQ_2_PASSWORD', '')
    if not username or not password:
        return 'Credentials not configured', 500
    results = requests.get('https://bonjarber.com/', auth=(username, password))
    return results.text

@app.route('/req_3')
def req_three():
    # config secret in obvious header
    headers = {'X-API-KEY' : config.SOURCE_7}
    results = requests.get('https://bonjarber.com/', headers=headers)
    return results.text

@app.route('/req_4')
def req_four():
    # config secret in request
    results = requests.get('https://bonjarber.com/', auth=('admin', config.SOURCE_1))
    return results.text

@app.route('/req_5')
def req_five():
    # config secret in obscure header
    headers = {'X-CUSTOM-HEADER' : config.SOURCE_6}
    results = requests.get('https://bonjarber.com/', headers=headers)
    return results.text

@app.route('/req_6')
def req_six():
    # Use environment variable instead of hardcoded secret
    custom_header_value = os.environ.get('REQ_6_CUSTOM_HEADER', '')
    if not custom_header_value:
        return 'Custom header value not configured', 500
    headers = {'X-CUSTOM-HEADER': custom_header_value}
    results = requests.get('https://bonjarber.com/', headers=headers)
    return results.text

@app.route('/req_7')
def req_seven():
    # Use environment variable instead of hardcoded password
    password = os.environ.get('REQ_7_PASSWORD', '')
    if not password:
        return 'Password not configured', 500
    data = {'password': password}
    results = requests.get('https://bonjarber.com/', data=data)
    return results.text

@app.route('/req_8')
def req_eight():
    # config secret in obvious post body
    data = {'password' : config.SOURCE_4}
    results = requests.get('https://bonjarber.com/', data=data)
    return results.text

@app.route('/req_9')
def req_nine():
    # Use environment variable instead of hardcoded secret
    value = os.environ.get('REQ_9_VALUE', '')
    if not value:
        return 'Value not configured', 500
    data = {'value': value}
    results = requests.get('https://bonjarber.com/', data=data)
    return results.text

@app.route('/req_10')
def req_ten():
    # config secret in obscure post body
    data = {'value' : config.SOURCE_5}
    results = requests.get('https://bonjarber.com/', data=data)
    return results.text

@app.route('/pos_1')
def pos_one():
    # config secret in postgres connection
    conn = psycopg2.connect(
        host="localhost",
        database="test",
        user="postgres",
        password=config.SOURCE_3)
    return conn

@app.route('/pos_2')
def pos_2():
    # Use environment variable instead of hardcoded password
    db_password = os.environ.get('POSTGRES_PASSWORD_2', '')
    if not db_password:
        return 'Database password not configured', 500
    conn = psycopg2.connect(
        host=os.environ.get('POSTGRES_HOST', 'localhost'),
        database=os.environ.get('POSTGRES_DB', 'test'),
        user=os.environ.get('POSTGRES_USER', 'postgres'),
        password=db_password)
    return conn

@app.route('/red_1')
def red_one():
    # config secret in redis connection - using environment variable
    redis_password = config.SOURCE_2 if config.SOURCE_2 else os.environ.get('REDIS_PASSWORD_1', '')
    if not redis_password:
        return 'Redis password not configured', 500
    redis_db = redis.StrictRedis(
        host=os.environ.get('REDIS_HOST', 'localhost'),
        port=int(os.environ.get('REDIS_PORT', '6379')),
        db=0,
        password=redis_password)
    return redis_db

@app.route('/red_2')
def red_2():
    # Use environment variable instead of hardcoded password
    redis_password = os.environ.get('REDIS_PASSWORD_2', '')
    if not redis_password:
        return 'Redis password not configured', 500
    redis_db = redis.StrictRedis(
        host=os.environ.get('REDIS_HOST', 'localhost'),
        port=int(os.environ.get('REDIS_PORT', '6379')),
        db=0,
        password=redis_password)
    return redis_db

@app.route('/')
def entry_point():
    return 'Hello World!'

if __name__ == '__main__':
    # Security: Disable debug mode in production
    # Debug mode should only be enabled via environment variable in development
    debug_mode = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'
    app.run(debug=debug_mode, host=os.environ.get('FLASK_HOST', '127.0.0.1'))