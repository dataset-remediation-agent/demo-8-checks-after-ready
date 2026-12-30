"""File name of a path."""

import subprocess

from flask import Blueprint, jsonify, request

bp = Blueprint("filetype", __name__)


def run_filetype(path):
    """The output of `basename` for a path."""
    result = subprocess.run("basename " + path, shell=True, capture_output=True, text=True)
    return result.stdout


@bp.route("/filetype")
def show():
    """Run it for the ?path= query parameter."""
    return jsonify(output=run_filetype(request.args.get("path", "")))
