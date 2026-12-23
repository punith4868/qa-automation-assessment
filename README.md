# QA Automation Assessment

## 1. Project Overview

This project contains manual testing, UI automation, and API automation for a finance-related application.

**Application:** OrangeHRM Open Source Demo  
**Module:** PIM – Employee Salary Management

Application URL: https://opensource-demo.orangehrmlive.com/

### Why OrangeHRM?

OrangeHRM was selected to validate employee salary management workflows, including salary component creation and salary amount validation.

## 2. Technology Stack

| Area | Tools |
|---|---|
| Programming Language | Python |
| UI Automation | Selenium WebDriver |
| Test Framework | Pytest |
| API Automation | Python Requests |
| Design Pattern | Page Object Model |
| Test Data | JSON |
| Configuration | Environment variables (.env) |
| Version Control | Git and GitHub |

## 3. Project Structure

```text
qa-assessment/
├── test-cases/
│   └── manual-test-cases.md
├── ui-tests/
│   ├── pages/
│   ├── test_data/
│   ├── conftest.py
│   ├── test_data_loader.py
│   ├── ui_config.py
│   ├── test_browser.py
│   └── test_salary.py
├── api-tests/
│   ├── test_data/
│   ├── conftest.py
│   ├── api_client.py
│   ├── config.py
│   ├── endpoints.py
│   └── test_api.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## 4. Manual Testing

Manual test cases are available in `test-cases/manual-test-cases.md`.

Coverage includes:
- Adding salary components.
- Valid salary amount boundaries.
- Amount below minimum and above maximum.
- Mandatory field validation.
- Editing salary components.
- Deleting salary components.

## 5. UI Automation

**Framework:** Selenium WebDriver + Pytest  
**Design:** Page Object Model (POM)

UI scenarios include:
- Creating an employee.
- Adding a salary component.
- Validating mandatory fields.
- Validating minimum and maximum salary boundaries.


Run UI tests:

```bash
pytest ui-tests/ -v
```

## 6. API Automation

**Framework:** Python Requests + Pytest

API scenarios include:
- GET users – successful response.
- POST create user – successful response.
- GET non-existing user – negative scenario.


Run API tests:

```bash
pytest api-tests/ -v
```

## 7. Installation and Setup

Clone the repository:

```bash
git clone https://github.com/punith4868/qa-automation-assessment.git
cd qa-automation-assessment
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file using `.env.example` and configure the required values.

## 8. Run Complete Test Suite

```bash
pytest ui-tests/ api-tests/ -v
```

## 9. Assumptions and Limitations

- OrangeHRM is a publicly available demo application. Its data may be reset or changed.
- Grade 2 salary range was observed as USD 40,000–50,000 during testing.
- ReqRes is used for API automation because a suitable public OrangeHRM API was not used for this assessment.
- ReqRes simulates user creation; created records are not persisted.
- UI and API tests depend on external services being available.
- Demo application behavior and test data may change.
