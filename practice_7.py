"""
practice_7.py — Lesson 8: Decorators

DECORATOR = a function that takes a function, wraps extra behaviour around it,
            and returns the wrapped version, without changing the original's code.
            @log_call above a function means:  func = log_call(func)

KEY RULES TO REMEMBER
1. The wrapper must `return result`, or every decorated function returns None.
2. Always use @functools.wraps(func), or every decorated function's __name__
   becomes "wrapper" (confusing logs and errors, and frameworks like Flask break).
3. Use *args, **kwargs in the wrapper and forward them UNCHANGED:
   func(*args, **kwargs), not func(amount). The wrapper doesn't know how the
   caller will pass the arguments, and func(amount) would drop any extra ones
   (e.g. original_txn_id in process_refund).

POSITIONAL vs KEYWORD ARGUMENTS
    charge_card(-50)          -> positional: matched by ORDER     -> args   = (-50,)   kwargs = {}
    charge_card(amount=-50)   -> keyword:    matched by NAME      -> args   = ()       kwargs = {"amount": -50}
Both mean the same thing to charge_card, but inside a wrapper the value
lands in a DIFFERENT place. So a wrapper that needs the value must check both.
(Like a settlement file: find a value by column number, or by column header.)
"""

import functools


# ---------------------------------------------------------------------------
# Decorator 1: logs when a function starts and finishes
# ---------------------------------------------------------------------------
def log_call(func):
    @functools.wraps(func)                  # keep the original's __name__ and docstring
    def wrapper(*args, **kwargs):           # accept any arguments
        print(f"starting:{func.__name__}")
        result = func(*args, **kwargs)      # run the inner function, passing everything unchanged
        print(f"finished:{func.__name__}")  # SKIPPED if func raises an error
        return result                       # without this, the caller gets None
    return wrapper


# ---------------------------------------------------------------------------
# Decorator 2: blocks the call if the amount is not positive
# ---------------------------------------------------------------------------
def validate_amount(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # The amount comes through ONE of two doors, never both:
        #   f(500)        -> args[0]
        #   f(amount=500) -> kwargs["amount"]
        # Find which door was used, then read from that one only.
        # (Checking both with `or` crashes: KeyError / IndexError on the empty one.)
        if args:                            # an empty tuple counts as False
            amount = args[0]
        else:
            amount = kwargs["amount"]

        if amount <= 0:
            raise ValueError("amount must be positive")  # the real function never runs
        return func(*args, **kwargs)        # forward everything, so it works for any function
    return wrapper


# ---------------------------------------------------------------------------
# STACKING DECORATORS: the FLOW
# ---------------------------------------------------------------------------
# BUILD (when Python reads the file), BOTTOM UP:
#   1. validate_amount(charge_card) -> wrapper V (holds the real charge_card)
#   2. log_call(wrapper V)          -> wrapper L (holds V)
#   3. the name charge_card now points to L
#      i.e. charge_card = log_call(validate_amount(charge_card))
#
#   charge_card -> [ L: log ] -> [ V: validate ] -> [ real charge_card ]
#
# CALL charge_card(500), OUTSIDE IN:
#   L prints "starting" -> V checks 500 > 0 OK -> real function returns "amount:500"
#   -> back to V -> back to L, which prints "finished" and returns the result
#
# CALL charge_card(-50):
#   L prints "starting" -> V raises ValueError -> the real function NEVER runs
#   -> the error travels back up into L, which stops there, so "finished" is SKIPPED
#   -> the error reaches our try/except
#
# Payment version: logger (gate 1) -> fraud check (gate 2) -> bank (real function).
# If the fraud check blocks the payment, the bank never sees it, and the logger
# never logs it as "finished".
#
# Interview line: the top decorator runs first. If an inner layer raises,
# the outer layer's "after" code is skipped (unless it uses try/finally).
@log_call
@validate_amount
def charge_card(amount):
    return f"amount:{amount}"


@log_call
def process_refund(amount, original_txn_id):
    return f"refund:{amount} for transaction_id:{original_txn_id}"


# ---------------------------------------------------------------------------
# TESTS: a SEPARATE try for each case
# One big try would skip everything after the first failure.
# try:    run code that might fail
# except: runs only if that error type happened; e holds the message
# After except, the program keeps running (no crash).
# Note: int("abc") also raises ValueError.
# ---------------------------------------------------------------------------
try:
    print(charge_card(500))                 # works
except ValueError as e:
    print("Error:", e)

try:
    print(charge_card(-50))                 # raises: positional path (args)
except ValueError as e:
    print("Error:", e)

try:
    print(charge_card(amount=-50))          # raises: keyword path (kwargs)
except ValueError as e:
    print("Error:", e)

print(process_refund(500, "txn-123"))
print(charge_card.__name__)                 # charge_card, which proves wraps works
