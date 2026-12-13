results = [
    {"name": "test_login", "status": "PASS", "duration": 3.2, "browser": "chrome"},
    {"name": "test_search", "status": "PASS", "duration": 1.8, "browser": "chrome"},
    {"name": "test_checkout", "status": "FAIL", "duration": 8.4, "browser": "firefox"},
    {"name": "test_logout", "status": "PASS", "duration": 0.9, "browser": "firefox"},
    {"name": "test_profile", "status": "FAIL", "duration": 2.1, "browser": "chrome"},
    {"name": "test_cart", "status": "FAIL", "duration": 4.7, "browser": "chrome"},
]


# =============================================================================
# ASSIGNMENT 1 — Rewrite                 (exercises/session02/comprehensions.py)
# =============================================================================

# TODO 1.1 — A list of every test name.
# Hint: no condition needed. The simplest possible comprehension.
names = [result["name"] for result in results]


# TODO 1.2 — A list of names of FAILED tests only.
# Hint: now you need the optional third part.
failed_test_names = [result["name"] for result in results if result["status"] == "FAIL"]

# TODO 1.3 — A list of names of tests slower than 2 seconds, UPPERCASED.
# Hint: the "what I want" part can be an expression, not just a lookup.
slow_tests = [result["name"].upper() for result in results if result["duration"] > 2.0]

# TODO 1.4 — A dict mapping each test name to its duration.
#            {"test_login": 3.2, "test_search": 1.8, ...}
# Hint: curly braces, and a colon between the key expression and the value
#       expression.
test_duration_map = {result["name"]: result["duration"] for result in results}

# TODO 1.5 — A SET of the browsers used. Two ways: once with a comprehension,
#            once without one at all.
# Hint: the second way is a single function call wrapping a comprehension you
#       already know how to write. Think about what set() does to a list.
browsers_used1 = set(result["browser"] for result in results)
browsers_used2 = {result["browser"] for result in results}

# TODO 1.6 — Counter-example: write this as a LOOP, not a comprehension.
#
#   PRINT one line per result, but ONLY for results where browser is chrome.
#   Each line: name, status, duration with an 's', browser in parentheses.
#   If duration is over 3.0, append " SLOW" to that line.
#
#   Expected output, exactly:
#     test_login      PASS   3.2s  (chrome) SLOW
#     test_search     PASS   1.8s  (chrome)
#     test_profile    FAIL   2.1s  (chrome)
#     test_cart       FAIL   4.7s  (chrome) SLOW
#
#   Then one comment line: why is a loop right here rather than a
#   comprehension?
#
# Hint: you could force this into a comprehension. Try it, see how it reads,
#       then write the loop. The point of this TODO is the comparison.

for result in results:
    if result["browser"] == "chrome":
        print_line = f"{result['name']:<15} {result['status']:<6} {result['duration']}s ({result['browser']})"
        if result["duration"] > 3.0:
            print_line+=" SLOW"

        print(print_line)
            

# This cannot be written as comprehension as there are multiple conditions involved and the output shape changes per item