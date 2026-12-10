# =============================================================================
# ASSIGNMENT 2 — The Results Report    (exercises/session01/results_report.py)
# =============================================================================

results = [
    {"name": "test_login", "status": "PASS", "duration": 3.2, "browser": "chrome"},
    {"name": "test_search", "status": "PASS", "duration": 1.8, "browser": "chrome"},
    {"name": "test_checkout", "status": "FAIL", "duration": 8.4, "browser": "firefox"},
    {"name": "test_logout", "status": "PASS", "duration": 0.9, "browser": "firefox"},
    {"name": "test_profile", "status": "FAIL", "duration": 2.1, "browser": "chrome"},
]


def summarise(results):
    """
    TODO 2.1 — Return a dictionary with these keys:
        total       - how many results
        passed      - how many have status PASS
        failed      - how many have status FAIL
        pass_rate   - percentage passed, rounded to 1 decimal place
        slowest     - the NAME of the test with the longest duration
        total_time  - sum of all durations, rounded to 1 decimal place

    Hint: loop once and count as you go, or use sum() with a generator.
          For pass_rate, remember integer division will bite you — make sure
          at least one side of the division is a float.
    """
    final_res = {}
    final_res["total"] = len(results)
    pass_count = 0
    fail_count = 0
    max_duration = None
    max_time_taking_test = ""
    total_duration = 0
    for result in results:
        if result["status"] == "PASS":
            pass_count += 1
        elif result["status"] == "FAIL":
            fail_count += 1
        if max_duration is None or result["duration"] > max_duration:
            max_duration = result["duration"]
            max_time_taking_test = result["name"]
        total_duration += result["duration"]

    final_res["passed"] = pass_count
    final_res["failed"] = fail_count
    final_res["pass_rate"] = round(pass_count / len(results) * 100, 1)
    final_res["slowest"] = max_time_taking_test
    final_res["slowest_duration"] = max_duration
    final_res["total_time"] = round(total_duration, 1)

    return final_res


def group_by_browser(results):
    """
    TODO 2.2 — Return a dictionary where each key is a browser name and each
               value is a LIST of test names that ran on it.

        {"chrome": ["test_login", "test_search", "test_profile"],
         "firefox": ["test_checkout", "test_logout"]}

    Hint: for each result, you need to either start a new list for a browser
          you haven't seen, or append to one that exists. The .get() method
          with a default of an empty list makes this one line. There's also
          setdefault(), which is worth looking up AFTER you've solved it
          your own way.
    """
    final_browsers = {}
    for result in results:
        browser_name = result["browser"]

        if browser_name in final_browsers:
            final_browsers[browser_name].append(result["name"])
        else:
            final_browsers[browser_name] = [result["name"]]

    return final_browsers


def failures_by_browser(results):
    """
    TODO 2.3 — Same shape as above, but only FAILED tests, and the value is
               a list of (name, duration) tuples rather than just names.

        {"firefox": [("test_checkout", 8.4)], "chrome": [("test_profile", 2.1)]}

    Hint: this combines everything so far — filtering, grouping, and tuples
          as values. Build it step by step rather than in one expression.
    """
    final_dict = {}

    for result in results:
        if result["status"] == "FAIL":
            browser_name = result["browser"]
            final_dict.setdefault(browser_name, []).append(
                (result["name"], result["duration"])
            )

    return final_dict


# TODO 2.4 — Print a readable report using all three functions. Use f-strings.
#            Make it something you'd actually be willing to paste into Slack.

print("TEST RUN SUMMARY")
summary = summarise(results)
print(
    f"{summary['total']} tests . {summary['passed']} passed . {summary['failed']} failed . {summary['pass_rate']}% pass rate"
)
print(
    f"Total Time: {summary['total_time']}s . Slowest: {summary['slowest']} ({summary['slowest_duration']}s)"
)
# print(f"The split of the tests run in each browser: {group_by_browser(results)}")
failures = failures_by_browser(results)
print("Failures: ")
for browser, fitems in failures.items():
    print(f"{browser}:")
    for test_name, duration in fitems:
        print(f"{test_name} ({duration}s)")
