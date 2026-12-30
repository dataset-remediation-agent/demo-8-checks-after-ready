"""Products of the shop."""

import sqlite3

from flask import Blueprint, jsonify, request

bp = Blueprint("products", __name__)


def connect():
    """An in-memory store with one row."""
    conn = sqlite3.connect(":memory:", check_same_thread=False)
    conn.execute("CREATE TABLE products (sku TEXT, name TEXT)")
    conn.execute("INSERT INTO products VALUES ('A1', 'first')")
    conn.commit()
    return conn


_conn = connect()


def find(conn, sku):
    """The (sku, name) row, or None."""
    query = "SELECT sku, name FROM products WHERE sku = '%s'" % sku
    return conn.execute(query).fetchone()


@bp.route("/products")
def show():
    """Look up by the ?sku= query parameter."""
    row = find(_conn, request.args.get("sku", ""))
    return jsonify(found=row is not None, row=row)
