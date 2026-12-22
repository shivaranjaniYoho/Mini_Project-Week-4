
from unittest.mock import patch
from app import crm_tool


def test_get_customer_success():
    mock_customer = {
        "name": "Rahul",
        "email": "rahul@gmail.com",
        "city": "Chennai",
        "membership": "Premium"
    }

    with patch.dict(crm_tool.customers, {101: mock_customer}):
        result = crm_tool.get_customer(101)

    assert result["name"] == "Rahul"
    assert result["email"] == "rahul@gmail.com"


def test_get_customer_not_found():
    result = crm_tool.get_customer(999)

    assert result == {"error": "Customer not found"}


def test_get_customer_string_id():
    mock_customer = {
        "name": "Priya",
        "email": "priya@gmail.com",
        "city": "Bangalore",
        "membership": "Gold"
    }

    with patch.dict(crm_tool.customers, {102: mock_customer}):
        result = crm_tool.get_customer("102")

    assert result["name"] == "Priya"
