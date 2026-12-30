"""listing: the output is passed on, with a fake process."""

import subprocess

from app import listing


def test_output_is_passed_on(monkeypatch):
    def fake_run(command, **kwargs):
        path = command.split()[-1]
        return subprocess.CompletedProcess(command, 0, stdout="output for " + path)

    monkeypatch.setattr(listing.subprocess, "run", fake_run)
    assert listing.run_listing("/srv/a.txt") == "output for /srv/a.txt"
