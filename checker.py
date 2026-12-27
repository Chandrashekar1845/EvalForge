def clean(text):
    return text.lower().replace("percent", "%").replace(" ", "")


tests = [
    {"question": "Minimum attendance?", "expected": "75%", "answer": "75 percent", "page": 4},
    {"question": "Total semesters?", "expected": "8", "answer": "6", "page": 2},
]

score = 0

for test in tests:
    if clean(test["answer"]) == clean(test["expected"]):
        print(test["question"], "- Pass")
        score = score + 1
    else:
        print(test["question"], "- Fail (check page", test["page"], ")")

print("Score:", score, "/", len(tests))
