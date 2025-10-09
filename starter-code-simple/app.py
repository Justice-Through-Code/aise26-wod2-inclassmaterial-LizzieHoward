# Simple Python API - Starting Point for GitHub Classroom Assignment
# Security issues have been fixed

from flask import Flask, request, jsonify
import sqlite3
import bcrypt
import os
import logging

app = Flask(__name__)

# Security Fix: Use environment variables for secrets
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///users.db")
API_SECRET = os.getenv("API_SECRET")

# Configure secure logging
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


def get_db_connection():
    return sqlite3.connect("users.db")


@app.route("/health")
def health_check():
    # Security Fix: Don't expose database connection details
    return jsonify({"status": "healthy"})


@app.route("/users", methods=["GET"])
def get_users():
    conn = get_db_connection()
    users = conn.execute("SELECT id, username FROM users").fetchall()
    conn.close()
    return jsonify({"users": [{"id": u[0], "username": u[1]} for u in users]})


@app.route("/users", methods=["POST"])
def create_user():
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")

    # Input validation
    if not username or not password:
        return jsonify({"error": "Username and password are required"}), 400

    # Security Fix: Use bcrypt for strong password hashing
    hashed_password = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())

    conn = get_db_connection()
    try:
        # Security Fix: Use parameterized queries to prevent SQL injection
        conn.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (username, hashed_password),
        )
        conn.commit()

        # Security Fix: Log without sensitive information
        logger.info(f"Created user: {username}")
        return jsonify({"message": "User created", "username": username})

    except sqlite3.IntegrityError:
        return jsonify({"error": "Username already exists"}), 409
    finally:
        conn.close()


@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")

    # Input validation
    if not username or not password:
        return jsonify({"error": "Username and password are required"}), 400

    conn = get_db_connection()
    try:
        # Security Fix: Use parameterized queries to prevent SQL injection
        user = conn.execute(
            "SELECT * FROM users WHERE username=?", (username,)
        ).fetchone()

        if user and bcrypt.checkpw(password.encode("utf-8"), user[2]):
            logger.info(f"Successful login for user: {username}")
            return jsonify({"message": "Login successful", "user_id": user[0]})
        else:
            logger.warning(f"Failed login attempt for user: {username}")
            return jsonify({"message": "Invalid credentials"}), 401

    finally:
        conn.close()


def init_db():
    conn = get_db_connection()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """
    )
    conn.commit()
    conn.close()


if __name__ == "__main__":
    init_db()
    # Security Fix: Disable debug mode in production
    app.run(debug=os.getenv("FLASK_ENV") == "development")
