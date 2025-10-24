#!/usr/bin/python
# coding: utf-8
from flask import Flask
import config
import requests
import psycopg2
import redis
import os

app = Flask(__name__)

@app.route('/req_1')
def req_one():
    # Use environment variable for API secret
    api_key = os.environ.get('API_KEY_REQ_1', config.API_KEY)
    headers = {'X-API-KEY' : api_key}
    results = requests.get('https://bonjarber.com/', headers=headers)
    return results.text

@app.route('/req_2')
def req_two():
    # Use environment variables for authentication
    username = os.environ.get('AUTH_USERNAME', 'admin')
    password = os.environ.get('AUTH_PASSWORD', config.PASSWORD)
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
    # Use environment variable for custom header
    custom_header = os.environ.get('CUSTOM_HEADER_VALUE', config.SOURCE_6)
    headers = {'X-CUSTOM-HEADER' : custom_header}
    results = requests.get('https://bonjarber.com/', headers=headers)
    return results.text

@app.route('/req_7')
def req_seven():
    # Use environment variable for password
    password = os.environ.get('REQ_7_PASSWORD', config.PASSWORD)
    data = {'password' : password}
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
    # Use environment variable for post body value
    value = os.environ.get('REQ_9_VALUE', config.SOURCE_5)
    data = {'value' : value}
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
    # Use environment variable for postgres password
    pg_password = os.environ.get('POSTGRES_PASSWORD', config.POSTGRES_PASSWORD)
    conn = psycopg2.connect(
        host="localhost",
        database="test",
        user="postgres",
        password=pg_password)
    return conn

@app.route('/red_1')
def red_one():
    # Use environment variable for redis password
    redis_password = os.environ.get('REDIS_PASSWORD', config.SOURCE_2)
    redis_db = redis.StrictRedis(host="localhost", port=6379, db=0, password=redis_password)
    return redis_db

@app.route('/red_2')
def red_2():
    # Use environment variable for redis password
    redis_password = os.environ.get('REDIS_PASSWORD_2', config.REDIS_PASSWORD)
    redis_db = redis.StrictRedis(host="localhost", port=6379, db=0, password=redis_password)
    return redis_db

@app.route('/')
def entry_point():
    return 'Hello World!'

if __name__ == '__main__':
    # Disable debug mode in production for security
    debug_mode = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'
    app.run(debug=debug_mode)