from agent import agent

test_cases = [
    {"q": "What is my leave balance?", "expected": "Leave balance"},
    {"q": "Apply leave for 2 days", "expected": "Leave approved"}
]

def evaluate():
    correct = 0

    for case in test_cases:
        result = str(agent(case["q"]))
        if case["expected"] in result:
            correct += 1

    accuracy = correct / len(test_cases)
    print(f"Accuracy: {accuracy * 100}%")

if __name__ == "__main__":
    evaluate()
