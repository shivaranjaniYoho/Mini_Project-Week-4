
def create_email(customer_name, order_id, order_status):
    subject = f"Update on your order {order_id}"

    body = f"""Dear {customer_name},

Thank you for contacting us.

We would like to inform you that your order {order_id}
is currently {order_status}.

Thank you for your patience.

Best regards,
Customer Support Team
"""

    return {
        "subject": subject,
        "body": body
    }
