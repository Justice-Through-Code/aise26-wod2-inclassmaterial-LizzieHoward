# User Management API

## Overview

This project is a secure, production-ready Flask-based API for user management. It provides endpoints for user registration, authentication, user listing, and health checks. The code has been refactored to follow security best practices and modern software engineering standards.

## Features

- **User registration**
- **User login**
- **User listing**
- **Health check endpoint**
- **Secure password hashing**
- **Parameterized database queries**
- **Environment-based secret management**
- **Input validation**
- **Comprehensive logging (no sensitive data)**
- **Automated tests, linting, and security scans via CI/CD**
- **Pre-commit hooks for code quality**

## Getting Started

### Prerequisites

- Python 3.8+
- [pip](https://pip.pypa.io/en/stable/)
- [virtualenv](https://virtualenv.pypa.io/en/latest/) (recommended)

### Installation

```bash
# Clone the repository
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>

# Create and activate a virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Environment Setup

Create a `.env` file in the project root and set your configuration variables:

```env
DATABASE_URL=sqlite:///users.db
API_SECRET=<your_api_secret>
FLASK_ENV=development
```

### Running the Application

```bash
python app.py
```

### Running Tests

```bash
pytest
```

## API Endpoints

### Health Check

```http
GET /health
```

### Create User

```http
POST /users
Content-Type: application/json

{
    "username": "john_doe",
    "password": "MySecurePassword123"
}
```

### Login

```http
POST /login
Content-Type: application/json

{
    "username": "john_doe",
    "password": "MySecurePassword123"
}
```

### List Users

```http
GET /users
```

## Security & Quality

- All secrets and configuration values are managed
