# Task 3 – End-to-End Testing

## Project Description

This project is created to test a simple customer support assistant.

It contains four tools:

1. Document Q&A
2. CRM Tool
3. Order Tool
4. Email Draft Tool

The project includes 10 end-to-end test scenarios and unit tests for the CRM and Order tools.

## Technologies Used

- Python
- Pytest
- CSV
- unittest.mock

## Features

- Answer questions using an employee policy document.
- Retrieve customer details.
- Retrieve order information.
- Generate customer email drafts.
- Record test results and response times.
- Test tools using mocked data.

## How to Run the Project

### 1. Activate the virtual environment

```powershell
.venv\Scripts\Activate.ps1
```

### 2. Run the application

```powershell
python main.py
```

### 3. Run end-to-end tests

```powershell
python tests/test_scenarios.py
```

### 4. Run unit tests

```powershell
python -m pytest -v
```

## Test Results

- Total end-to-end scenarios: 10
- Passed: 10
- Failed: 0
- CRM and Order unit tests: 6 passed
- Failures fixed: 2

## Output Files

- `test_results/scenario_results.csv` – Scenario results and response times.
- `test_report.md` – Complete testing report.

## Conclusion

The project successfully tested the four tools using different scenarios. Two failures were identified and fixed. All end-to-end scenarios and unit tests passed in the final run.