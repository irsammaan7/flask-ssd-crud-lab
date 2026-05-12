# Flask Student CRUD Lab (Secure Web Foundations)

## Overview

Small **Flask** web application demonstrating **CRUD** operations on a **Student** model with **SQLite**, **forms**, **CSRF protection**, **password hashing** (bcrypt), and hardened **session cookie** settings suitable for coursework discussion.

## Technologies

Python 3 · Flask · Flask-SQLAlchemy · Flask-WTF / WTForms · Flask-Bcrypt · CSRFProtect · SQLite

## Features

- Student records: create, read, update, delete (per implemented routes)  
- User model with hashed passwords  
- CSRF tokens on forms  
- Session cookie flags (`HTTPONLY`, `SECURE`, `SameSite`) configured for teaching secure defaults  

## How to run

1. Create a virtual environment (recommended) in this directory:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

2. Install dependencies (add **Flask-Bcrypt** if `import flask_bcrypt` fails—it is used in `app.py`):

   ```bash
   pip install -r requirements.txt
   pip install Flask-Bcrypt
   ```

3. Set a strong `SECRET_KEY` in `app.py` or via environment for anything beyond local dev.

4. Start the app:

   ```bash
   python app.py
   ```

5. Open the URL shown in the terminal (default Flask `http://127.0.0.1:5000` unless configured otherwise).

## Learning outcomes

- Applied **OWASP-minded** basics: CSRF, password storage, cookie flags  
- Used **SQLAlchemy** ORM and Flask patterns for maintainable structure  
- Distinguished **dev convenience** (`debug=True`) from **production** hardening  
