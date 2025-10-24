#!/usr/bin/python
# coding: utf-8
"""
Secure Flask Application

Security improvements:
- All hardcoded secrets removed and replaced with environment variables
- Debug mode disabled by default
- Proper error handling for missing credentials
"""

from flask import Flask, jsonify
import config
import requests
import psycopg2
import redis
import os

app = Flask(__name__)

# Security: Disable debug mode in production
# Debug mode can be enabled via FLASK_DEBUG environment variable for development
app.config['DEBUG'] = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'

@app.route('/req_1')
def req_one():
    """API request with API key from environment variable"""
    if not config.API_KEY:
        return jsonify({'error': 'API_KEY not configured'}), 500
    headers = {'X-API-KEY': config.API_KEY}
    try:
        results = requests.get('https://bonjarber.com/', headers=headers)
        return results.text
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/req_2')
def req_two():
    """API request with authentication from environment variable"""
    if not config.PASSWORD:
        return jsonify({'error': 'PASSWORD not configured'}), 500
    try:
        results = requests.get('https://bonjarber.com/', auth=('admin', config.PASSWORD))
        return results.text
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/req_3')
def req_three():
    """API request with config secret in header"""
    if not config.SOURCE_7:
        return jsonify({'error': 'SOURCE_7 not configured'}), 500
    headers = {'X-API-KEY': config.SOURCE_7}
    try:
        results = requests.get('https://bonjarber.com/', headers=headers)
        return results.text
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/req_4')
def req_four():
    """API request with config secret in authentication"""
    if not config.SOURCE_1:
        return jsonify({'error': 'SOURCE_1 not configured'}), 500
    try:
        results = requests.get('https://bonjarber.com/', auth=('admin', config.SOURCE_1))
        return results.text
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/req_5')
def req_five():
    """API request with custom header from environment"""
    if not config.SOURCE_6:
        return jsonify({'error': 'SOURCE_6 not configured'}), 500
    headers = {'X-CUSTOM-HEADER': config.SOURCE_6}
    try:
        results = requests.get('https://bonjarber.com/', headers=headers)
        return results.text
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/req_6')
def req_six():
    """API request with custom header from environment"""
    if not config.APIKEY:
        return jsonify({'error': 'APIKEY not configured'}), 500
    headers = {'X-CUSTOM-HEADER': config.APIKEY}
    try:
        results = requests.get('https://bonjarber.com/', headers=headers)
        return results.text
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/req_7')
def req_seven():
    """API request with password in post body from environment"""
    if not config.PASSWORD:
        return jsonify({'error': 'PASSWORD not configured'}), 500
    data = {'password': config.PASSWORD}
    try:
        results = requests.get('https://bonjarber.com/', data=data)
        return results.text
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/req_8')
def req_eight():
    """API request with config secret in post body"""
    if not config.SOURCE_4:
        return jsonify({'error': 'SOURCE_4 not configured'}), 500
    data = {'password': config.SOURCE_4}
    try:
        results = requests.get('https://bonjarber.com/', data=data)
        return results.text
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/req_9')
def req_nine():
    """API request with value in post body from environment"""
    if not config.APP_SECRET:
        return jsonify({'error': 'APP_SECRET not configured'}), 500
    data = {'value': config.APP_SECRET}
    try:
        results = requests.get('https://bonjarber.com/', data=data)
        return results.text
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/req_10')
def req_ten():
    """API request with config secret in post body"""
    if not config.SOURCE_5:
        return jsonify({'error': 'SOURCE_5 not configured'}), 500
    data = {'value': config.SOURCE_5}
    try:
        results = requests.get('https://bonjarber.com/', data=data)
        return results.text
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/pos_1')
def pos_one():
    """PostgreSQL connection with credentials from environment"""
    if not config.SOURCE_3:
        return jsonify({'error': 'SOURCE_3 not configured'}), 500
    try:
        conn = psycopg2.connect(
            host="localhost",
            database="test",
            user="postgres",
            password=config.SOURCE_3)
        return jsonify({'status': 'connected'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/pos_2')
def pos_2():
    """PostgreSQL connection with credentials from environment"""
    if not config.POSTGRES_PASSWORD:
        return jsonify({'error': 'POSTGRES_PASSWORD not configured'}), 500
    try:
        conn = psycopg2.connect(
            host="localhost",
            database="test",
            user="postgres",
            password=config.POSTGRES_PASSWORD)
        return jsonify({'status': 'connected'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/red_1')
def red_one():
    """Redis connection with credentials from environment"""
    if not config.SOURCE_2:
        return jsonify({'error': 'SOURCE_2 not configured'}), 500
    try:
        redis_db = redis.StrictRedis(host="localhost", port=6379, db=0, password=config.SOURCE_2)
        return jsonify({'status': 'connected'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/red_2')
def red_2():
    """Redis connection with credentials from environment"""
    if not config.REDIS_PASSWORD:
        return jsonify({'error': 'REDIS_PASSWORD not configured'}), 500
    try:
        redis_db = redis.StrictRedis(host="localhost", port=6379, db=0, password=config.REDIS_PASSWORD)
        return jsonify({'status': 'connected'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/')
def entry_point():
    """Health check endpoint"""
    return 'Hello World!'

if __name__ == '__main__':
    # Security: Never run with debug=True in production
    # Use FLASK_DEBUG environment variable to enable debug mode in development
    debug_mode = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'
    app.run(debug=debug_mode)