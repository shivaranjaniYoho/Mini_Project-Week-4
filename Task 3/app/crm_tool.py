
# Sample customer database

customers = {
    101: {
        "name": "Rahul",
        "email": "rahul@gmail.com",
        "city": "Chennai",
        "membership": "Premium"
    },
    102: {
        "name": "Priya",
        "email": "priya@gmail.com",
        "city": "Bangalore",
        "membership": "Gold"
    },
    103: {
        "name": "Arun",
        "email": "arun@gmail.com",
        "city": "Hyderabad",
        "membership": "Basic"
    }
}


def get_customer(customer_id):
    try:
        customer_id = int(customer_id)
    except (ValueError, TypeError):
        return {"error": "Invalid customer ID"}

    customer = customers.get(customer_id)

    if customer:
        return customer

    return {"error": "Customer not found"}
