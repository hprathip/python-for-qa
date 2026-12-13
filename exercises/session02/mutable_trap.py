# =============================================================================
# ASSIGNMENT 3 — Reproduce and Fix         (exercises/session02/mutable_trap.py)
# =============================================================================


# TODO 3.1 — Write the broken version exactly as in the lesson:
#            a function add_test(name, suite=[]) that appends and returns.
#            Call it three times with different names, printing each time.
#            Confirm you see the accumulation.
def add_test1(name, suite=[]):
    suite.append(name)

    return suite


print(add_test1("test_cart"))
print(add_test1("test_checkout"))
print(add_test1("test_home"))

# TODO 3.2 — Print the function's __defaults__ and look at what's in there.
#            Write one comment line saying what you're looking at.
print(add_test1.__defaults__)
# (['test_cart', 'test_checkout', 'test_home'],) -- is the output of all the arguments that are appended to the suite list glued to the function

# TODO 3.3 — Now prove the other half: call it ONCE passing your own list,
#            and show that call is unaffected by the accumulated default.
# Hint: this is the detail people miss. The bug only bites callers who rely
#       on the default.
print(add_test1("test_login", ["regression"]))
# to the existing list which has regresssion, the new test got added - ['regression', 'test_login']


# TODO 3.4 — Write the fixed version using the None sentinel. Prove it with
#            the same three calls.
def add_test(name, suite=None):
    if suite is None:
        suite = []

    suite.append(name)

    return suite


print(add_test("test_cart"))
print(add_test("test_checkout"))
print(add_test("test_home"))

# TODO 3.5 — In a comment, write YOUR OWN explanation of why the bug happens.
#            Not copied from the lesson. If you can't write it from scratch,
#            you don't have it yet — reread Part 3 and try again.
# Hint: the whole explanation turns on one word: WHEN. When is the default
#       list actually created?

# Never use a mutable type — list, set or dict — as a default argument. 
# The default object is created once, when the def line is executed, and it is stored on the function itself. 
# Every call that doesn't supply that argument receives the same object, so changes made by one call are visible to the next. 
# Use None as the default and create the real container inside the function body, which runs fresh on every call.