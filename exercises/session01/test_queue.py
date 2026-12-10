# =============================================================================
# ASSIGNMENT 1 — The Test Queue            (exercises/session01/test_queue.py)
# =============================================================================

suites = ["smoke", "regression", "sanity"]

# TODO 1.1 — Add "accessibility" to the end of suites.
suites.append("accessibility")


# TODO 1.2 — "smoke" must always run first, and a new suite "build_verify"
#            must run before it. Insert it at the front.
suites.insert(0, "build_verify")


# TODO 1.3 — "sanity" has been retired. Remove it by name, not by position.
suites.remove("sanity")


# TODO 1.4 — Print the first two suites only, using a slice.
print(suites[:2])


# TODO 1.5 — Below is a list of (test_name, duration_seconds) tuples.
#            Find the slowest test WITHOUT using max().
#            Print it as:  Slowest: test_checkout (8.4s)
# Hint: keep two variables for the best-so-far name and duration, start the
#       duration at 0, and loop. Unpack each tuple in the for statement itself.

timings = [
    ("test_login", 3.2),
    ("test_search", 1.8),
    ("test_checkout", 8.4),
    ("test_logout", 0.9),
]

max_time = None
time_taking_test = ""
for test_name, time_taken in timings:
    if max_time is None or time_taken > max_time:
        max_time = time_taken
        time_taking_test = test_name

print(f"Slowest: {time_taking_test} ({max_time}s)")


# TODO 1.6 — Now do the same thing with max() and a key argument, and print it.
#            Compare the two. You should be able to say in one sentence what
#            max() did for you.
slowest = max(timings, key=lambda item: item[1])
print(f"Slowest: {slowest[0]} ({slowest[1]}s)")
