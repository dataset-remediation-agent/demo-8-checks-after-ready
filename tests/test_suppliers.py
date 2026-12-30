"""Tests for suppliers."""

from app.suppliers import connect, find
from app.web import app


def test_find_returns_the_row():
    assert find(connect(), "A1") == ("A1", "first")


def test_find_unknown_returns_none():
    assert find(connect(), "B2") is None


def test_route():
    assert app.test_client().get("/suppliers", query_string={"code": "A1"}).get_json()["found"] is True
