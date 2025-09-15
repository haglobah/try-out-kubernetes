#!/usr/bin/env python3

from flask import Flask
import os

app = Flask(__name__)
version = os.environ.get('VERSION', 'v1')

@app.route('/')
def hello():
    return f'Hello from THE IMPROVED version {version}!\n'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
