# BookReviewWebsite

A Django-based book review website where users can browse books, read details, add reviews, and manage their own reading activity.

## Overview

BookReviewWebsite is a simple web application for book lovers. It allows users to:
- explore a collection of books
- search for books by title
- view detailed information about each book
- register and sign in to an account
- add new books and authors
- leave ratings and written reviews
- edit or delete their own reviews

This project is built using Python and Django, with SQLite as the local database.

## Features

- Book listing page with search functionality
- Book detail pages with summaries and reviews
- User authentication (sign up, sign in, sign out)
- Add books and authors
- Review and rating system
- Personal review management
- Media support for book cover images
- Simple admin-ready Django project structure

## Tech Stack

- Python
- Django
- SQLite
- HTML templates
- Media uploads for book covers

## Project Structure

bookreviewwebsite/
├── bookreviewwebsite/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── core/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   ├── views.py
│   └── migrations/
├── templates/
├── media/
├── db.sqlite3
├── manage.py
└── README.md
