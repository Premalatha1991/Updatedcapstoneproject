from tools import check_leave_balance, apply_leave

def agent(user_query):
    thought = f"Understanding query: {user_query}"

    if "balance" in user_query.lower():
        action = "check_leave_balance"
        result = check_leave_balance("employee_1")

    elif "apply leave" in user_query.lower():
        action = "apply_leave"
        result = apply_leave("employee_1", 2)

    else:
        action = "RAG search"
        result = "Fetching from knowledge base..."

    reflection = f"Was the answer correct? {'Yes' if result else 'No'}"

    return {
        "thought": thought,
        "action": action,
        "result": result,
        "reflection": reflection
    }
