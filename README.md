[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/poikKJX0)
# Overview 

The goal of this assignment is to have you incorporate Google's reCAPTCHA service to a web app. CAPTCHA is an acronym for Completely Automated Public Turing test to tell Computers and Humans Apart and is considered a security enhancement for applications. 

# Instructions 

To enable reCAPTCHA you will need to follow the steps below. 

## Create and Select a Project

Create a Google API project [here](https://console.cloud.google.com/projectcreate). Then select the project. 

## Register a New Site

Register a new site [here](https://www.google.com/recaptcha/admin/create) using the parameters below: 

* Label: 26SCSC4028-hwk07
* reCAPTCHA type: Challenge based (v2)
* Domain: 127.0.0.1

Two keys will be generated: 

* Site (public) key: used in the communication between the browser (client-side) and your web app.
* Secret (private) key: used in the communication between your web app (server-side) and Google's reCAPTCHA API.

## Configure the Web App

Configure the reCAPTCHA keys in [src/app/__init__.py](src/app/__init__.py). Finish the required coding to enable CAPTCHA verification in [src/app/routes.py](src/app/routes.py) and [templates/index.html](templates/index.html).