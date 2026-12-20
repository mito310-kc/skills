"""Postgres job queue. One worker polls every second."""

import sqlite3


def enqueue(kind: str, payload: str) -> None:
    conn = sqlite3.connect("jobs.db")
    conn.execute(
        "INSERT INTO jobs (kind, payload, state) VALUES (?, ?, 'queued')",
        (kind, payload),
    )
    conn.commit()
    conn.close()


def claim() -> tuple | None:
    conn = sqlite3.connect("jobs.db")
    row = conn.execute(
        "SELECT id, kind, payload FROM jobs WHERE state = 'queued' ORDER BY id LIMIT 1"
    ).fetchone()
    if row is not None:
        conn.execute("UPDATE jobs SET state = 'running' WHERE id = ?", (row[0],))
        conn.commit()
    conn.close()
    return row
