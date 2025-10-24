#!/usr/bin/python
# coding: utf-8
from flask import Flask
import config
import requests
import psycopg2
import redis
import os
from flask_talisman import Talisman
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)

# Enable security headers
Talisman(app,
         force_https=True,
         strict_transport_security=True,
         content_security_policy={
             'default-src': "'self'",
             'script-src': "'self'",
             'style-src': "'self'",
             'img-src': "'self'"
         })

# Configure app securely
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', os.urandom(32))
app.config['SESSION_COOKIE_SECURE'] = True
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'

@app.route('/req_1')
def req_one():
    # SECURITY FIX: Use environment variables instead of hardcoded secrets
    api_key = os.environ.get('API_KEY_REQ1')
    if not api_key:
        return 'API key not configured', 500
    headers = {'X-API-KEY': api_key}
    results = requests.get('https://bonjarber.com/', headers=headers)
    return results.text

@app.route('/req_2')
def req_two():
    # SECURITY FIX: Use environment variables for authentication
    admin_user = os.environ.get('ADMIN_USER', 'admin')
    admin_pass = os.environ.get('ADMIN_PASSWORD')
    if not admin_pass:
        return 'Admin password not configured', 500
    results = requests.get('https://bonjarber.com/', auth=(admin_user, admin_pass))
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
    # SECURITY FIX: Use environment variables instead of hardcoded secrets
    custom_header_value = os.environ.get('CUSTOM_HEADER_VALUE')
    if not custom_header_value:
        return 'Custom header value not configured', 500
    headers = {'X-CUSTOM-HEADER': custom_header_value}
    results = requests.get('https://bonjarber.com/', headers=headers)
    return results.text

@app.route('/req_7')
def req_seven():
    # SECURITY FIX: Use environment variables for password
    password = os.environ.get('REQ7_PASSWORD')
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
    # SECURITY FIX: Use environment variables for secret value
    value = os.environ.get('REQ9_VALUE')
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
    # SECURITY FIX: Use environment variables for database credentials
    db_host = os.environ.get('DB_HOST', 'localhost')
    db_name = os.environ.get('DB_NAME', 'test')
    db_user = os.environ.get('DB_USER', 'postgres')
    db_password = os.environ.get('DB_PASSWORD')
    if not db_password:
        return 'Database password not configured', 500
    conn = psycopg2.connect(
        host=db_host,
        database=db_name,
        user=db_user,
        password=db_password)
    return conn

@app.route('/red_1')
def red_one():
    # config secret in redis connection
    redis_db = redis.StrictRedis(host="localhost", port=6379, db=0, password=config.SOURCE_2)
    return redis_db

@app.route('/red_2')
def red_2():
    # SECURITY FIX: Use environment variables for Redis credentials
    redis_host = os.environ.get('REDIS_HOST', 'localhost')
    redis_port = int(os.environ.get('REDIS_PORT', '6379'))
    redis_password = os.environ.get('REDIS_PASSWORD')
    if not redis_password:
        return 'Redis password not configured', 500
    redis_db = redis.StrictRedis(host=redis_host, port=redis_port, db=0, password=redis_password)
    return redis_db

@app.route('/')
def entry_point():
    return 'Hello World!'

if __name__ == '__main__':
    # SECURITY FIX: Disabled debug mode to prevent information disclosure
    # Debug mode should never be enabled in production
    app.run(debug=False, host='127.0.0.1', port=5000)