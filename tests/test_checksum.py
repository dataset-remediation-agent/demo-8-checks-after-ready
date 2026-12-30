"""Tests for checksum."""

from app.checksum import run_checksum


def test_output(tmp_path):
    file = tmp_path / "a.txt"
    file.write_text("one two\n\n")
    assert run_checksum(str(file)).split()[1] == "9"
