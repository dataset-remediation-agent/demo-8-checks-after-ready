"""The lookup against a fake connection, without a database."""

from app.database import get_user_by_username


class FakeCursor:
    def __init__(self, row):
        self.row = row

    def fetchone(self):
        return self.row


class FakeConnection:
    def __init__(self, row):
        self.row = row

    def execute(self, query, parameters=()):
        return FakeCursor(self.row)


def test_lookup_returns_the_row_of_the_connection():
    row = (7, "carol", "carol@example.com")
    assert get_user_by_username(FakeConnection(row), "carol") == row


def test_lookup_returns_none_without_a_row():
    assert get_user_by_username(FakeConnection(None), "carol") is None
