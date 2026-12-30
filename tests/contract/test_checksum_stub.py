"""checksum: the output is passed on, with a fake process."""

import subprocess

from app import checksum


def test_output_is_passed_on(monkeypatch):
    def fake_run(command, **kwargs):
        path = command.split()[-1]
        return subprocess.CompletedProcess(command, 0, stdout="output for " + path)

    monkeypatch.setattr(checksum.subprocess, "run", fake_run)
    assert checksum.run_checksum("/srv/a.txt") == "output for /srv/a.txt"
