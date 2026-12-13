# =============================================================================
# ASSIGNMENT 4 — Flexible Config        (exercises/session02/flexible_config.py)
# =============================================================================


def create_driver_config(browser="chrome", **options):
    """
    TODO 4.1 — Return a config dictionary with these keys:
        browser   - from the parameter
        headless  - from options, defaulting to True
        timeout   - from options, defaulting to 30
        window    - from options, defaulting to "1920,1080"
        extras    - a dict of any options that weren't one of the above

    Hint: .get() with a default handles the first few. For `extras`, you need
          the options that are left over — a dict comprehension with a
          condition, filtering out the keys you already consumed.
    """
    result_dict = {}
    result_dict["browser"] = browser
    result_dict["headless"] = options.get("headless", True)
    result_dict["timeout"] = options.get("timeout", 30)
    result_dict["window"] = options.get("window", "1920, 1080")
    result_dict["extras"] = {k: v for k, v in options.items() if k not in result_dict}

    return result_dict


# TODO 4.2 — Call it four ways:
#            - no arguments at all
#            - browser only
#            - browser plus two known options
#            - browser plus an option nobody anticipated (e.g. proxy="...")
#            Confirm the unanticipated one lands in `extras` rather than
#            crashing. That resilience is the whole point of **kwargs.
print(create_driver_config())
print(create_driver_config("firefox"))
print(create_driver_config("edge", headless=False, timeout=60))
print(create_driver_config("chrome", proxy="True"))

# TODO 4.3 — Define this dict, then pass it to create_driver_config as
#            keyword arguments in ONE call:
#
#               saved_config = {"browser": "firefox", "timeout": 60,
#                               "headless": False}
#
# Hint: one symbol in front of the dict name. This is how a config file
#       becomes a function call, and you'll write it for real in Phase 2.
saved_config = {"browser": "firefox", "timeout": 60, "headless": False}
print(create_driver_config(**saved_config))

# TODO 4.4 — One comment line: what would go wrong if create_driver_config
#            took fifteen named parameters instead of **options?
# Hint: think about every existing call site, and about who has to change
#       when a sixteenth option appears.

# Fifteen parameter names actually can be tough on the memory, forcing the programmer to focus on the signature rather than logic.
# And if another option needs to be added, the function needs to be updated, ensuring that this change is documented so the other collaboraters also take note of the name
# with fifteen named parameters, a caller cannot pass anything the author didn't anticipate. 
# Someone needs --disable-gpu next week and their only option is to modify your function and wait for it to ship. 
# With **options it lands in extras and works today. 
# That's the resilience argument, and it's why framework entry points almost always take **kwargs
