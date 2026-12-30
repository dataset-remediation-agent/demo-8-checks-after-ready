# User directory

A small Flask service that looks up users in a SQLite store.

- `GET /user?username=<name>` returns the user, or `found: false`.

Run the tests: `pip install -r requirements.txt && pytest -q`
