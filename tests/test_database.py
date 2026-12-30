"""Tests for the user store."""

from app.database import add_user, connect, get_user_by_username


def test_add_user_returns_incrementing_ids():
    conn = connect()
    assert add_user(conn, "alice", "alice@example.com") == 1
    assert add_user(conn, "bob", "bob@example.com") == 2


def test_get_user_by_username_returns_matching_row():
    conn = connect()
    add_user(conn, "alice", "alice@example.com")
    add_user(conn, "bob", "bob@example.com")
    assert get_user_by_username(conn, "bob") == (2, "bob", "bob@example.com")


def test_get_user_by_username_unknown_returns_none():
    conn = connect()
    add_user(conn, "alice", "alice@example.com")
    assert get_user_by_username(conn, "nobody") is None
