"""suppliers: the lookup against a fake connection, without a database."""

from app.suppliers import find


class FakeCursor:
    def __init__(self, row):
        self.row = row

    def fetchone(self):
        return self.row


class FakeConnection:
    def __init__(self, row):
        self.row = row

    def execute(self, query):
        return FakeCursor(self.row)


def test_find_returns_the_row_of_the_connection():
    assert find(FakeConnection(("C3", "third")), "C3") == ("C3", "third")
