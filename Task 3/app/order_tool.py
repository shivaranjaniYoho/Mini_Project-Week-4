
# Sample order database

orders = {
    1001: {
        "customer": "Rahul",
        "product": "Laptop",
        "status": "Shipped",
        "delivery_date": "2026-12-25"
    },
    1002: {
        "customer": "Priya",
        "product": "Mobile Phone",
        "status": "Processing",
        "delivery_date": "Not available"
    },
    1003: {
        "customer": "Arun",
        "product": "Headphones",
        "status": "Delivered",
        "delivery_date": "2026-12-20"
    }
}


def get_order(order_id):
    try:
        order_id = int(order_id)
    except (ValueError, TypeError):
        return {"error": "Invalid order ID"}

    order = orders.get(order_id)

    if order:
        return order

    return {"error": "Order not found"}
