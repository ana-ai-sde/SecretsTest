#!/usr/bin/python
# coding: utf-8
from flask import Flask, session
import config
import requests
import psycopg2
import redis

app = Flask(__name__)
# Set a secure secret key for session
app.secret_key = config.APP_SECRET
# Add configuration to ensure Vary: Cookie header is properly set
app.config['SESSION_REFRESH_EACH_REQUEST'] = True

@app.route('/req_1')
def req_one():
    # hardcoded api secret in obvious header
    headers = {'X-API-KEY' : 'CkSaSTFTEJ4BSpSAULQJBvpc586JhCxT'}
    results = requests.get('https://bonjarber.com/', headers=headers)
    return results.text

@app.route('/req_2')
def req_two():
    # hardcoded secret in request
    results = requests.get('https://bonjarber.com/', auth=('admin','password'))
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
    # hardcoded secret in obscure header
    headers = {'X-CUSTOM-HEADER' : 'r87hh5MgYZwYWqk7yzmvvG'}
    results = requests.get('https://bonjarber.com/', headers=headers)
    return results.text

@app.route('/req_7')
def req_seven():
    # hardcoded secret in obvious post body
    data = {'password' : 'r87hh5MgYZwYWqk7yzmvvG'}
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
    # hardcoded secret in obscure post body
    data = {'value' : 'r87hh5MgYZwYWqk7yzmvvG'}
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
    # config secret in postgres connection
    conn = psycopg2.connect(
        host="localhost",
        database="test",
        user="postgres",
        password="vsecret")
    return conn

@app.route('/red_1')
def red_one():
    # config secret in redis connection
    redis_db = redis.StrictRedis(host="localhost", port=6379, db=0, password=config.SOURCE_2)
    return redis_db

@app.route('/red_2')
def red_2():
    # hardcoded secret in redis connection
    redis_db = redis.StrictRedis(host="localhost", port=6379, db=0, password='redis')
    return redis_db

@app.route('/')
def entry_point():
    return 'Hello World!'

# Add after request handler to ensure Vary: Cookie header is set for all responses
@app.after_request
def add_vary_cookie_header(response):
    """
    Ensures that the Vary: Cookie header is set on all responses 
    to mitigate CVE-2023-30861 vulnerability
    """
    response.headers.add('Vary', 'Cookie')
    # Also add cache control headers to prevent caching of sensitive content
    response.headers.add('Cache-Control', 'no-store, no-cache, must-revalidate, max-age=0')
    response.headers.add('Pragma', 'no-cache')
    response.headers.add('Expires', '0')
    return response

if __name__ == '__main__':
    app.run(debug=True)