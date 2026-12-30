"""Count the words of a file."""

import subprocess

from flask import Blueprint, jsonify, request

bp = Blueprint("wordcount", __name__)


def run_wordcount(path):
    """The output of `wc -w` for a path."""
    result = subprocess.run("wc -w " + path, shell=True, capture_output=True, text=True)
    return result.stdout


@bp.route("/wordcount")
def show():
    """Run it for the ?path= query parameter."""
    return jsonify(output=run_wordcount(request.args.get("path", "")))
