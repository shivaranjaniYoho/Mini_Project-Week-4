
from app.email_tool import create_email

draft = create_email(
    customer_name="Rahul",
    order_id=1001,
    order_status="Shipped"
)

print("Email Draft")
print("Subject:", draft["subject"])
print("Body:")
print(draft["body"])
