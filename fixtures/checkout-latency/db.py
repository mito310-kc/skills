"""Order lookup. The orders table has no index on user_id."""

import sqlite3
import time


def load_order(user_id: str) -> dict:
    conn = sqlite3.connect("orders.db")
    started = time.perf_counter()
    row = conn.execute(
        "SELECT id, items FROM orders WHERE user_id = ?",
        (user_id,),
    ).fetchone()
    waited_ms = (time.perf_counter() - started) * 1000
    conn.close()
    if row is None:
        return {"items": [], "waited_ms": waited_ms}
    return {"id": row[0], "items": [], "waited_ms": waited_ms}
