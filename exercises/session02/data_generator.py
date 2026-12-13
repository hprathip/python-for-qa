results = [
    {"name": "test_login", "status": "PASS", "duration": 3.2, "browser": "chrome"},
    {"name": "test_search", "status": "PASS", "duration": 1.8, "browser": "chrome"},
    {"name": "test_checkout", "status": "FAIL", "duration": 8.4, "browser": "firefox"},
    {"name": "test_logout", "status": "PASS", "duration": 0.9, "browser": "firefox"},
    {"name": "test_profile", "status": "FAIL", "duration": 2.1, "browser": "chrome"},
    {"name": "test_cart", "status": "FAIL", "duration": 4.7, "browser": "chrome"},
]

# =============================================================================
# ASSIGNMENT 2 — Test Data Generator     (exercises/session02/data_generator.py)
# =============================================================================


def make_result(name, status="PASS", duration=1.0, browser="chrome"):
    """
    TODO 2.1 — Return a result dictionary with these four fields.

    Already written for you — but read the signature carefully and answer in a
    comment: why must `name` come first, and what breaks if you move it after
    `status`?
    """
    return {"name": name, "status": status, "duration": duration, "browser": browser}


# Parameters without defaults must come before parameters with defaults. name has no default; status, duration and browser all do. So name leads.
# name has no default, so it must precede the defaulted parameters — otherwise positional arguments would have no unambiguous slot to fill, and Python raises a SyntaxError at definition time.

# TODO 2.2 — Create three results using make_result():
#            - one with all defaults
#            - one overriding only the browser
#            - one overriding status and duration, using keyword arguments
# Hint: the whole point of defaults is that the common case stays short.
print(make_result("test_cart"))
print(make_result(name="test_home", browser="firefox"))
print(make_result(name="test_checkout", status="FAIL", duration=2.3))


def make_suite(count, prefix="test", **overrides):
    """
    TODO 2.3 — Return a LIST of `count` result dictionaries, named
               "test_1", "test_2", ... using `prefix`.

               Any keyword overrides passed in should be applied to every
               generated result:
                   make_suite(3, browser="firefox")
               should give three firefox results.

    Hint: build the name with an f-string, then hand the overrides through to
          make_result. There's a syntax for turning a dict back into keyword
          arguments — Part 4 covers it, so do this TODO after reading Part 4.
    """
    return [make_result(f"{prefix}_{i}", **overrides) for i in range(1, count + 1)]

    # """
    # TODO 2.4 — Rewrite last night's summarise() using comprehensions and sum().
    #            Same keys as before, but note: `slowest` is the NAME only, and
    #            `slowest_duration` is separate. Facts, not sentences.

    # Hint: sum() with a comprehension inside counts things neatly —
    #       sum(1 for r in results if ...) is a counting idiom worth knowing.
    #       For the slowest, max() with a key argument.
    # """


# TODO 2.5 — Add a guard clause to summarise() so it survives being handed an
#            empty list. Decide yourself what it should return and defend the
#            choice in a comment.
# Hint: there's a real design question here. Is a pass rate of 0% honest when
#       nothing ran? What would you want to see on a dashboard?


def summarise(results):

    if not results:
        return {
            "total": 0,
            "passed": 0,
            "failed": 0,
            "pass_rate": 0.0,
            "slowest": None,
            "slowest_duration": None,
            "total_time": 0.0,
        }
    final_res = {}
    final_res["total"] = len(results)

    total_duration = sum(r["duration"] for r in results)
    pass_count = sum(1 for r in results if r["status"] == "PASS")
    final_res["passed"] = pass_count
    final_res["failed"] = sum(1 for r in results if r["status"] == "FAIL")
    final_res["pass_rate"] = round(pass_count / len(results) * 100, 1)
    slowest = max(results, key=lambda r: r["duration"])
    final_res["slowest"] = slowest["name"]
    final_res["slowest_duration"] = slowest["duration"]
    final_res["total_time"] = round(total_duration, 1)

    return final_res
