'''
CSC 4028 - Software Security Testing - Spring 2026
Instructor: Thyago Mota
Student:
Description: Homework 07 - reCAPTCHA
'''

from flask import Flask

app = Flask('reCAPTCHA')

# consider using an ENVIRONMENT VARIABLE to improve security
app.secret_key = 'you-will-never-guess'

# TODO: enter your reCAPTCHA keys below
# To improve security consider defining those keys on a separate file not shared to version control systems
app.config['RECAPTCHA_PUBLIC_KEY'] = 'enter-your-site-key'
app.config['RECAPTCHA_PRIVATE_KEY'] = 'enter-your-secret-key'

from app import routes