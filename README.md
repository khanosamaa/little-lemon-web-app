# Little Lemon Web Application (Django REST API)

This project implements a RESTful API for the Little Lemon restaurant using Django and Django REST Framework.

## Features
- Menu and Booking APIs
- User Registration & Authentication
- MySQL Database
- Unit Tests
- Static HTML page
- Token-based Authentication

## Setup

Clone the repository and install dependencies:

pip install django djangorestframework mysqlclient

Create database:
CREATE DATABASE littlelemon;

Run migrations:
python manage.py makemigrations
python manage.py migrate

Run server:
python manage.py runserver

## API Endpoints

Authentication:
POST /api/registration/
POST /api/login/

Menu:
GET /api/menu/
POST /api/menu/
GET /api/menu/<id>/
PUT /api/menu/<id>/
DELETE /api/menu/<id>/

Bookings:
GET /api/bookings/
POST /api/bookings/

## Unit Tests

python manage.py test

## Static Page

http://127.0.0.1:8000/

## Testing

Use Insomnia or Postman to test the APIs.