# Petrolhead – Secure Flask Capstone Application

## Overview

**Petrolhead** is a secure, containerized Flask web application designed for car enthusiasts.  
It demonstrates secure coding practices, database integration, and production-style deployment.  
The application includes multiple functional pages: Home, Gallery, and Feedback, with persistent storage of user-submitted messages.

---

## Features

- **Home Page:** Welcome message, introduction, and site navigation.
- **Gallery Page:** Displays car images.
- **Feedback Page:** Allows users to submit feedback via a form with input sanitization.
- **Security Practices:**
  - CSRF protection using Flask-WTF
  - User input sanitization using `markupsafe.escape`
  - SQLAlchemy ORM prevents SQL injection
  - Template structure separates HTML, CSS, and JS
- **Containerized Deployment:** Runs inside Docker for isolation and simulation of production.

---

## Application Structure

