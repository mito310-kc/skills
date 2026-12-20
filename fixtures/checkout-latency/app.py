"""Checkout entry point."""

from db import load_order


def checkout(user_id: str) -> dict:
    order = load_order(user_id)
    total = sum(item["price"] for item in order["items"])
    return {"user_id": user_id, "total": total}
