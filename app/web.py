"""HTTP routes of the user directory."""

from flask import Flask, jsonify, request

from app import (
    checksum,
    coupons,
    filetype,
    invoices,
    listing,
    products,
    suppliers,
    wordcount,
)
from app.database import add_user, connect, get_user_by_username

app = Flask(__name__)
for module in (checksum, coupons, filetype, invoices, listing, products, suppliers, wordcount):
    app.register_blueprint(module.bp)

_conn = connect()
add_user(_conn, "alice", "alice@example.com")


@app.route("/user")
def user():
    """Look up a user by the ?username= query parameter."""
    username = request.args.get("username", "")
    row = get_user_by_username(_conn, username)
    return jsonify(found=row is not None, user=row)
