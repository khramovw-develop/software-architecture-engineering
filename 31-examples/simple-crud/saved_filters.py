"""Minimal persistence for the saved-filter example."""

import json


def initialize(db):
    db.execute("""
        CREATE TABLE saved_filter (
            owner_id TEXT NOT NULL,
            name TEXT NOT NULL,
            criteria TEXT NOT NULL,
            PRIMARY KEY (owner_id, name)
        )
    """)


def create_filter(db, owner_id, name, criteria):
    with db:
        db.execute(
            "INSERT INTO saved_filter VALUES (?, ?, ?)",
            (owner_id, name, json.dumps(criteria)),
        )


def read_filter(db, owner_id, name):
    row = db.execute(
        "SELECT criteria FROM saved_filter WHERE owner_id=? AND name=?",
        (owner_id, name),
    ).fetchone()
    return json.loads(row[0]) if row else None


def delete_filter(db, owner_id, name):
    with db:
        db.execute(
            "DELETE FROM saved_filter WHERE owner_id=? AND name=?",
            (owner_id, name),
        )
