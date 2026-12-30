"""Checksum of a file."""

import subprocess

from flask import Blueprint, jsonify, request

bp = Blueprint("checksum", __name__)


def run_checksum(path):
    """The output of `cksum` for a path."""
    result = subprocess.run("cksum " + path, shell=True, capture_output=True, text=True)
    return result.stdout


@bp.route("/checksum")
def show():
    """Run it for the ?path= query parameter."""
    return jsonify(output=run_checksum(request.args.get("path", "")))
