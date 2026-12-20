"""Three REST routes for the admin UI."""

ORDERS = [{"id": "o1", "state": "open"}]


def list_orders() -> list:
    return list(ORDERS)


def get_order(order_id: str) -> dict | None:
    for order in ORDERS:
        if order["id"] == order_id:
            return order
    return None


def mark_packed(order_id: str) -> dict | None:
    order = get_order(order_id)
    if order is None:
        return None
    order["state"] = "packed"
    return order
