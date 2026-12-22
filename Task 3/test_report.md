# End-to-End Testing Report

## 1. Project Overview

This project was created to test a customer support assistant. It contains four tools: Document Q&A, CRM, Order and Email Draft.

The main purpose was to check whether all features work correctly and identify problems through testing.

## 2. Testing Scenarios

A total of 10 scenarios were created.

| No. | Scenario | Tool Used | Result |
|---|---|---|---|
| 1 | Working hours | Document Tool | PASS |
| 2 | Leave policy | Document Tool | PASS |
| 3 | Work from home | Document Tool | PASS |
| 4 | CEO favourite food | Document Tool | PASS |
| 5 | Number of employees | Document Tool | PASS |
| 6 | Find customer Rahul | CRM Tool | PASS |
| 7 | Find customer Priya | CRM Tool | PASS |
| 8 | Check Rahul's order status | Order Tool | PASS |
| 9 | Check Priya's delivery date | Order Tool | PASS |
| 10 | Create customer email | Email Draft Tool | PASS |

## 3. Test Results

- Total scenarios: 10
- Passed: 10
- Failed: 0
- Success rate: 100%

All 10 scenarios passed in the final test run.

## 4. Response Time

Response times were recorded during testing.

| Scenario | Response Time |
|---|---:|
| Working hours | 0.54 ms |
| Leave policy | 0.74 ms |
| Work from home | 0.58 ms |
| CEO favourite food | 1.79 ms |
| Number of employees | 1.20 ms |
| Find customer Rahul | 0.01 ms |
| Find customer Priya | 0.01 ms |
| Check Rahul's order | 0.01 ms |
| Check Priya's order | 0.01 ms |
| Create customer email | 0.01 ms |

Average response time: 0.49 ms.

## 5. Failures Found and Fixed

During the first test run, two failures were found.

**Failure 1: CRM Tool**

The CRM tool did not accept a customer ID provided as a string.

Fix: Added integer conversion to the customer ID.

**Failure 2: Order Tool**

The Order tool did not accept an order ID provided as a string.

Fix: Added integer conversion to the order ID.

After fixing these issues, both scenarios passed.

## 6. Unit Testing

Unit tests were written for the CRM and Order tools using mocked database records.

CRM tests:
- Customer found successfully.
- Customer not found.
- String customer ID accepted.

Order tests:
- Order found successfully.
- Order not found.
- String order ID accepted.

Final unit test result: 6 passed.

## 7. Security Check

A `.gitignore` file was created to exclude environment files and temporary Python files.

The project also includes a check for possible hardcoded API keys, passwords and tokens.

Security scan result: Pending final verification.

## 8. Conclusion

The end-to-end testing project was completed successfully.

All 10 scenarios passed after fixing two issues. The CRM and Order unit tests also passed.

This project helped me understand how to test different tools, record response times, identify failures and fix problems in Python.