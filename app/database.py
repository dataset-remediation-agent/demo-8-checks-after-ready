"""A minimal SQLite-backed user store."""

import sqlite3


def connect():
    """Open a fresh in-memory database and create the schema."""
    conn = sqlite3.connect(":memory:", check_same_thread=False)
    conn.execute(
        "CREATE TABLE users ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT, "
        "username TEXT NOT NULL, "
        "email TEXT NOT NULL)"
    )
    conn.commit()
    return conn


def add_user(conn, username, email):
    """Insert a user and return the new row id."""
    cur = conn.execute(
        "INSERT INTO users (username, email) VALUES (?, ?)",
        (username, email),
    )
    conn.commit()
    return cur.lastrowid


def get_user_by_username(conn, username):
    """Look up a user by username. Returns (id, username, email) or None."""
    query = (
        "SELECT id, username, email FROM users "
        "WHERE username = '%s'" % username
    )
    return conn.execute(query).fetchone()
