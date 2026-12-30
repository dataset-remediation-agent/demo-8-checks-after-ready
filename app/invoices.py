"""Invoices."""

import sqlite3

from flask import Blueprint, jsonify, request

bp = Blueprint("invoices", __name__)


def connect():
    """An in-memory store with one row."""
    conn = sqlite3.connect(":memory:", check_same_thread=False)
    conn.execute("CREATE TABLE invoices (number TEXT, customer TEXT)")
    conn.execute("INSERT INTO invoices VALUES ('A1', 'first')")
    conn.commit()
    return conn


_conn = connect()


def find(conn, number):
    """The (number, customer) row, or None."""
    query = "SELECT number, customer FROM invoices WHERE number = '%s'" % number
    return conn.execute(query).fetchone()


@bp.route("/invoices")
def show():
    """Look up by the ?number= query parameter."""
    row = find(_conn, request.args.get("number", ""))
    return jsonify(found=row is not None, row=row)
