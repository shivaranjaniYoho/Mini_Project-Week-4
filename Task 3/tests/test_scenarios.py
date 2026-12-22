import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import time
import csv
from pathlib import Path

from app.document_tool import answer_document_question
from app.crm_tool import get_customer
from app.order_tool import get_order
from app.email_tool import create_email


# Store all test results
results = []


def run_scenario(name, category, tool, test_function, check_function):
    start_time = time.perf_counter()

    try:
        response = test_function()
        passed = check_function(response)
        status = "PASS" if passed else "FAIL"

    except Exception as error:
        response = str(error)
        status = "FAIL"

    response_time = (time.perf_counter() - start_time) * 1000

    result = {
        "scenario": name,
        "category": category,
        "status": status,
        "response_time_ms": round(response_time, 2),
        "tool_used": tool,
        "response": str(response).replace("\n", " ")
    }

    results.append(result)

    print(f"\nTest: {name}")
    print(f"Status: {status}")
    print(f"Response time: {response_time:.2f} ms")
    print(f"Tool used: {tool}")
    print(f"Response: {response}")


# --------------------------------
# 3 DOCUMENT QUESTIONS
# --------------------------------

run_scenario(
    "Working hours",
    "Document",
    "Document Tool",
    lambda: answer_document_question("What are the working hours?"),
    lambda r: "9:00 AM" in r and "6:00 PM" in r
)

run_scenario(
    "Leave policy",
    "Document",
    "Document Tool",
    lambda: answer_document_question("What is the leave policy?"),
    lambda r: "20 days" in r
)

run_scenario(
    "Work from home",
    "Document",
    "Document Tool",
    lambda: answer_document_question("Can employees work from home?"),
    lambda r: "two days" in r and "manager approval" in r
)


# --------------------------------
# 2 UNANSWERABLE QUESTIONS
# --------------------------------

run_scenario(
    "CEO favourite food",
    "Unanswerable",
    "Document Tool",
    lambda: answer_document_question("What is the CEO's favourite food?"),
    lambda r: "I don't know" in r
)

run_scenario(
    "Number of company employees",
    "Unanswerable",
    "Document Tool",
    lambda: answer_document_question("How many employees work here?"),
    lambda r: "I don't know" in r
)


# --------------------------------
# 2 CRM QUESTIONS
# --------------------------------

run_scenario(
    "Find customer Rahul",
    "CRM",
    "CRM Tool",
    lambda: get_customer(101),
    lambda r: r.get("name") == "Rahul"
)

run_scenario(
    "Find customer Priya",
    "CRM",
    "CRM Tool",
    lambda: get_customer("102"),
    lambda r: r.get("name") == "Priya"
)


# --------------------------------
# 2 ORDER QUESTIONS
# --------------------------------

run_scenario(
    "Check Rahul's order status",
    "Order",
    "Order Tool",
    lambda: get_order(1001),
    lambda r: r.get("status") == "Shipped"
)

run_scenario(
    "Check Priya's delivery date",
    "Order",
    "Order Tool",
    lambda: get_order("1002"),
    lambda r: r.get("delivery_date") == "Not available"
)


# --------------------------------
# 1 EMAIL DRAFT
# --------------------------------

run_scenario(
    "Create customer email",
    "Email",
    "Email Draft Tool",
    lambda: create_email("Rahul", 1001, "Shipped"),
    lambda r: "Rahul" in r["body"] and "1001" in r["subject"]
)


# --------------------------------
# SAVE RESULTS TO CSV
# --------------------------------

output_file = Path("test_results/scenario_results.csv")

with open(output_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)


# --------------------------------
# FINAL SUMMARY
# --------------------------------

passed_count = sum(1 for r in results if r["status"] == "PASS")
failed_count = sum(1 for r in results if r["status"] == "FAIL")

print("\n========== TEST SUMMARY ==========")
print("Total scenarios:", len(results))
print("Passed:", passed_count)
print("Failed:", failed_count)
print("Results saved to:", output_file)
