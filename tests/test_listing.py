"""Tests for listing."""

from app.listing import run_listing


def test_output(tmp_path):
    file = tmp_path / "a.txt"
    file.write_text("one two\n\n")
    assert run_listing(str(tmp_path)) == "a.txt\n"
