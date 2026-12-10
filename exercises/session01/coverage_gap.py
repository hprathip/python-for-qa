# =============================================================================
# ASSIGNMENT 3 — Coverage Gap            (exercises/session01/coverage_gap.py)
# =============================================================================

all_test_cases = {
    "test_login", "test_logout", "test_search", "test_checkout",
    "test_profile", "test_settings", "test_notifications",
}

executed = {
    "test_login", "test_search", "test_checkout",
    "test_profile", "test_legacy_payment",   # this one isn't in the official list
}


# TODO 3.1 — Which test cases did NOT run? Use a set operation, not a loop.
# Hint: one operator. Think about what "in the first group but not the second"
#       means arithmetically.
un_run = all_test_cases-executed


# TODO 3.2 — Which executed tests are NOT in the official list? These are
#            "orphan" tests — a real problem in large suites, usually a test
#            that outlived the feature it covered.
# Hint: the same operator, the other way round.
orphans = executed-all_test_cases

# TODO 3.3 — What ran AND is official? Use the intersection operator.
official_tcs = all_test_cases & executed

# TODO 3.4 — Coverage percentage: of the official test cases, what share ran?
#            Round to 1 decimal place. Print as:  Coverage: 71.4%
# Hint: the numerator is the answer to 3.3, not the size of `executed` —
#       orphans must not inflate your coverage number. This distinction is
#       exactly the kind of thing that makes a metric dishonest.

coverage_percent = round(len(official_tcs)/len(all_test_cases)*100,1)

# TODO 3.5 — Print a gap report: coverage percentage, the un-run tests sorted
#            alphabetically, and the orphans.
# Hint: sets have no order, so sorted() is needed for stable output.
#       Any report that prints in random order is a bad report.
print("GAP REPORT")
print(f"Coverage percentage: {coverage_percent}% . un-run tests: {sorted(un_run)} . orphans: {sorted(orphans)}")