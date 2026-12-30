"""List the files of a folder."""

import subprocess

from flask import Blueprint, jsonify, request

bp = Blueprint("listing", __name__)


def run_listing(path):
    """The output of `ls -1` for a path."""
    result = subprocess.run("ls -1 " + path, shell=True, capture_output=True, text=True)
    return result.stdout


@bp.route("/listing")
def show():
    """Run it for the ?path= query parameter."""
    return jsonify(output=run_listing(request.args.get("path", "")))
