'''
CSC 4028 - Software Security Testing - Spring 2026
Instructor: Thyago Mota
Student:
Description: Homework 07 - reCAPTCHA
'''

import os
from flask import Flask

_base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
app = Flask('reCAPTCHA', template_folder=os.path.join(_base_dir, 'templates'), static_folder=os.path.join(_base_dir, 'static'))

app.secret_key = os.environ.get('FLASK_SECRET_KEY', 'you-will-never-guess')

secrets_path = os.path.join(os.path.dirname(__file__), '..', '..', 'secret.txt')
secrets = {}
with open(secrets_path) as f:
    for line in f:
        key, _, value = line.strip().partition('=')
        secrets[key] = value

app.config['RECAPTCHA_PUBLIC_KEY'] = secrets['Site_Key']
app.config['RECAPTCHA_PRIVATE_KEY'] = secrets['Secret_Key']

from app import routes