import functools


# Decorator 1: logs when a function starts and finishes
def log_call(func):
    @functools.wraps(func)                 # keep the original's __name__ and docstring
    def wrapper(*args, **kwargs):          # accept any arguments
        print(f"starting:{func.__name__}")
        result = func(*args, **kwargs)     # run the original, passing everything unchanged
        print(f"finished:{func.__name__}") # skipped if func raises an error
        return result                      # without this, the caller would get None
    return wrapper


# Decorator 2: blocks the call if the amount is not positive
def validate_amount(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # The amount can arrive positionally, as in f(500),
        # or by keyword, as in f(amount=500). Read it from the one that was used.
        if args:
            amount = args[0]
        else:
            amount = kwargs["amount"]
        if amount <= 0:
            raise ValueError("amount must be positive")  # the original never runs
        return func(*args, **kwargs)       # forward everything, so it works for any function
    return wrapper


# Stacking: charge_card = log_call(validate_amount(charge_card))
# log_call is the outer layer, so "starting" prints before validation runs.
@log_call
@validate_amount
def charge_card(amount):
    return f"amount:{amount}"


@log_call
def process_refund(amount, original_txn_id):
    return f"refund:{amount} for transaction_id:{original_txn_id}"


# Tests: a separate try for each case, so one failure doesn't skip the rest
try:
    print(charge_card(500))                # works
except ValueError as e:
    print("Error:", e)

try:
    print(charge_card(-50))                # raises: positional path
except ValueError as e:
    print("Error:", e)

try:
    print(charge_card(amount=-50))         # raises: keyword path
except ValueError as e:
    print("Error:", e)

print(process_refund(500, "txn-123"))
print(charge_card.__name__)                # charge_card, which proves wraps works