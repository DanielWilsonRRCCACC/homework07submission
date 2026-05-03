'''
CSC 4028 - Software Security Testing - Spring 2026
Instructor: Thyago Mota
Student:
Description: Homework 07 - reCAPTCHA
'''

from app import app
from flask import render_template, redirect, url_for, request
from app.forms import MyForm
import requests

@app.route('/', methods=['GET','POST'])
def index():
    form = MyForm()
    if form.validate_on_submit():
        token = request.form.get('g-recaptcha-response')
        verify = requests.post('https://www.google.com/recaptcha/api/siteverify', data={
            'secret': app.config['RECAPTCHA_PRIVATE_KEY'],
            'response': token
        }).json()
        if verify.get('success'):
            return f'Welcome, {form.name.data}! You have been verified as a human.'
        else:
            return 'reCAPTCHA verification failed. Are you a bot?'
    return render_template('index.html', form=form)
