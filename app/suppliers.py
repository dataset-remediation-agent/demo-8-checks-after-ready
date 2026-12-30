"""Suppliers."""

import sqlite3

from flask import Blueprint, jsonify, request

bp = Blueprint("suppliers", __name__)


def connect():
    """An in-memory store with one row."""
    conn = sqlite3.connect(":memory:", check_same_thread=False)
    conn.execute("CREATE TABLE suppliers (code TEXT, company TEXT)")
    conn.execute("INSERT INTO suppliers VALUES ('A1', 'first')")
    conn.commit()
    return conn


_conn = connect()


def find(conn, code):
    """The (code, company) row, or None."""
    query = "SELECT code, company FROM suppliers WHERE code = '%s'" % code
    return conn.execute(query).fetchone()


@bp.route("/suppliers")
def show():
    """Look up by the ?code= query parameter."""
    row = find(_conn, request.args.get("code", ""))
    return jsonify(found=row is not None, row=row)
