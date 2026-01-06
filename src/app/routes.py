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

# TODO: incorporate reCaptcha to this page
@app.route('/', methods=['GET','POST'])
def index():
    form = MyForm()
    if form.validate_on_submit():
        return 'Humm... It is still not clear if you are a human or a bot!'
    return render_template('index.html', form=form)
