'''
CSC 4028 - Software Security Testing - Spring 2026
Instructor: Thyago Mota
Student:
Description: Homework 07 - reCAPTCHA
'''

from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired

class MyForm(FlaskForm):
    name = StringField('Name', validators=[DataRequired()])
    submit = SubmitField('Submit')
