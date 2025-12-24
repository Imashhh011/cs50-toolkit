import sqlite3
import hashlib
import re
from datetime import datetime


def connect_db():
    return sqlite3.connect("database/checker.db")


def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS password_checks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            password_hash TEXT,
            strength TEXT,
            checked_at TEXT
        )
    """)

    conn.commit()
    conn.close()


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def check_strength(password):
    if len(password) < 8:
        return "Weak"

    if (re.search(r"[A-Z]", password) and
        re.search(r"[a-z]", password) and
        re.search(r"[0-9]", password) and
        re.search(r"[^A-Za-z0-9]", password)):
        return "Strong"

    return "Medium"


def save_result(password, strength):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO password_checks (password_hash, strength, checked_at)
        VALUES (?, ?, ?)
    """, (hash_password(password), strength, datetime.now().isoformat()))

    conn.commit()
    conn.close()


if __name__ == "__main__":
    create_table()

    user_password = input("Enter password: ")
    strength = check_strength(user_password)

    save_result(user_password, strength)

    print(f"Password strength: {strength}")
