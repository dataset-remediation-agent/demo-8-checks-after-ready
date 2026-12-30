"""Tests for the HTTP routes."""

from app.web import app


def test_user_route_finds_seeded_user():
    body = app.test_client().get("/user?username=alice").get_json()
    assert body["found"] is True
    assert body["user"][1] == "alice"


def test_user_route_unknown_user():
    body = app.test_client().get("/user?username=ghost").get_json()
    assert body["found"] is False
