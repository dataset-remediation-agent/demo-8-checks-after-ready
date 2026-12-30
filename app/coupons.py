"""Discount coupons."""

import sqlite3

from flask import Blueprint, jsonify, request

bp = Blueprint("coupons", __name__)


def connect():
    """An in-memory store with one row."""
    conn = sqlite3.connect(":memory:", check_same_thread=False)
    conn.execute("CREATE TABLE coupons (token TEXT, discount TEXT)")
    conn.execute("INSERT INTO coupons VALUES ('A1', 'first')")
    conn.commit()
    return conn


_conn = connect()


def find(conn, token):
    """The (token, discount) row, or None."""
    query = "SELECT token, discount FROM coupons WHERE token = '%s'" % token
    return conn.execute(query).fetchone()


@bp.route("/coupons")
def show():
    """Look up by the ?token= query parameter."""
    row = find(_conn, request.args.get("token", ""))
    return jsonify(found=row is not None, row=row)
