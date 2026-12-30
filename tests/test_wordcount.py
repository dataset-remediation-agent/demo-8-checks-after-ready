"""Tests for wordcount."""

from app.wordcount import run_wordcount


def test_output(tmp_path):
    file = tmp_path / "a.txt"
    file.write_text("one two\n\n")
    assert run_wordcount(str(file)).split()[0] == "2"
