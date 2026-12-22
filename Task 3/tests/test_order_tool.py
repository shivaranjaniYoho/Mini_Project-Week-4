
from unittest.mock import patch
from app import order_tool


def test_get_order_success():
    mock_order = {
        "customer": "Rahul",
        "product": "Laptop",
        "status": "Shipped",
        "delivery_date": "2026-12-25"
    }

    with patch.dict(order_tool.orders, {1001: mock_order}):
        result = order_tool.get_order(1001)

    assert result["customer"] == "Rahul"
    assert result["status"] == "Shipped"


def test_get_order_not_found():
    result = order_tool.get_order(9999)

    assert result == {"error": "Order not found"}


def test_get_order_string_id():
    mock_order = {
        "customer": "Priya",
        "product": "Mobile Phone",
        "status": "Processing",
        "delivery_date": "Not available"
    }

    with patch.dict(order_tool.orders, {1002: mock_order}):
        result = order_tool.get_order("1002")

    assert result["customer"] == "Priya"
    assert result["status"] == "Processing"
