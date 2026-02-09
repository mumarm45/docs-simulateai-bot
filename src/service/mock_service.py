"""
Mock HR external service.

Simulates dynamic employee data that would normally come from
an HR system (vacation balance, employee directory, payroll).
"""

import logging

logger = logging.getLogger(__name__)

# --- Hardcoded mock data ---

_EMPLOYEES = {
    "E001": {
        "name": "Alice Johnson",
        "department": "Engineering",
        "title": "Senior Developer",
        "hire_date": "2019-03-15",
        "email": "alice.johnson@company.com",
    },
    "E002": {
        "name": "Bob Smith",
        "department": "Marketing",
        "title": "Marketing Manager",
        "hire_date": "2021-07-01",
        "email": "bob.smith@company.com",
    },
    "E003": {
        "name": "Carol Williams",
        "department": "Human Resources",
        "title": "HR Specialist",
        "hire_date": "2017-01-10",
        "email": "carol.williams@company.com",
    },
}

_VACATION_BALANCES = {
    "E001": {"total_days": 20, "used_days": 8, "remaining_days": 12},
    "E002": {"total_days": 15, "used_days": 10, "remaining_days": 5},
    "E003": {"total_days": 25, "used_days": 3, "remaining_days": 22},
}

_PAYROLL_INFO = {
    "E001": {"next_pay_date": "2026-02-28", "pay_frequency": "monthly"},
    "E002": {"next_pay_date": "2026-02-28", "pay_frequency": "monthly"},
    "E003": {"next_pay_date": "2026-02-28", "pay_frequency": "monthly"},
}


# --- Public service functions ---

def get_vacation_balance(employee_id: str) -> str:
    employee_id = employee_id.strip().upper()
    if employee_id not in _VACATION_BALANCES:
        return f"No vacation record found for employee ID '{employee_id}'. Valid IDs: {', '.join(_EMPLOYEES.keys())}"
    bal = _VACATION_BALANCES[employee_id]
    name = _EMPLOYEES[employee_id]["name"]
    return (
        f"{name} (ID: {employee_id}) has {bal['remaining_days']} vacation days "
        f"remaining out of {bal['total_days']} total ({bal['used_days']} used)."
    )


def get_employee_info(employee_id: str) -> str:
    employee_id = employee_id.strip().upper()
    if employee_id not in _EMPLOYEES:
        return f"No employee found with ID '{employee_id}'. Valid IDs: {', '.join(_EMPLOYEES.keys())}"
    emp = _EMPLOYEES[employee_id]
    return (
        f"Name: {emp['name']}, Department: {emp['department']}, "
        f"Title: {emp['title']}, Hire Date: {emp['hire_date']}, Email: {emp['email']}"
    )


def get_next_pay_date(employee_id: str) -> str:
    employee_id = employee_id.strip().upper()
    if employee_id not in _PAYROLL_INFO:
        return f"No payroll record found for employee ID '{employee_id}'. Valid IDs: {', '.join(_EMPLOYEES.keys())}"
    pay = _PAYROLL_INFO[employee_id]
    name = _EMPLOYEES[employee_id]["name"]
    return (
        f"{name}'s next pay date is {pay['next_pay_date']} "
        f"(pay frequency: {pay['pay_frequency']})."
    )


# Registry mapping tool names to callable functions
TOOL_REGISTRY = {
    "get_vacation_balance": get_vacation_balance,
    "get_employee_info": get_employee_info,
    "get_next_pay_date": get_next_pay_date,
}
