leave_db = {
    "employee_1": {"balance": 12}
}

def check_leave_balance(employee_id):
    return f"Leave balance: {leave_db.get(employee_id, {}).get('balance', 0)} days"

def apply_leave(employee_id, days):
    if leave_db[employee_id]["balance"] >= days:
        leave_db[employee_id]["balance"] -= days
        return f"Leave approved for {days} days"
    return "Insufficient balance"
