tests = [
    {"question": "Minimum attendance?", "expected": "75%", "answer": "75%", "page": 4},
    {"question": "Total semesters?", "expected": "8", "answer": "6", "page": 2},
]

score = 0

for test in tests:
    if test["answer"] == test["expected"]:
        print(test["question"], "- Pass")
        score = score + 1
    else:
        print(test["question"], "- Fail (check page", test["page"], ")")

print("Score:", score, "/", len(tests))
