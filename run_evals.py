import json
import sys
from mock_llm import ask_llm

THRESHOLD = 0.8  # 80%

with open("evals.json") as f:
    cases = json.load(f)

passed = 0
for case in cases:
    answer = ask_llm(case["input"])
    ok = answer == case["expected"]
    if ok:
        passed += 1
    print(f"{'✅' if ok else '❌'} {case['input']!r} -> {answer} (expected {case['expected']})")

rate = passed / len(cases)
print(f"\nPass rate: {rate:.0%} (threshold {THRESHOLD:.0%})")

if rate < THRESHOLD:
    print("FAIL: below threshold, blocking merge")
    sys.exit(1)

print("PASS: safe to merge")