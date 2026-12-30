"""Tests for filetype."""

from app.filetype import run_filetype


def test_output(tmp_path):
    file = tmp_path / "a.txt"
    file.write_text("one two\n\n")
    assert run_filetype(str(file)) == "a.txt\n"
