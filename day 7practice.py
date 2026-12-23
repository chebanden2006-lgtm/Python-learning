def check_price(price):
    if price <= 0:
        raise ValueError(f"price must be > 0, got {price}")   # function STOPS here
    return price

try:
    check_price(-10)
except ValueError as e:
    print("  caught:", e)

print("")
print("Task 1")
print("")

"""
Write safe_float(text).
- If text can be converted to a float → return the float.
- If not → print f"Error: '{text}' is not a number" and return None.

Test with: "415.20", "N/A", "" (empty string), "  98.5 " (with spaces).
"""

def safe_float(text):
    try:
        p = float(text)
        return p
    except ValueError:
        print(f"Error: '{text}' is not a number")
        return None


print(safe_float("415.20"))
print(safe_float("N/A"))
print(safe_float(""))
print(safe_float(" 98.5 "))



print("")
print("Task 2")
print("")

"""
Write average_price(prices) that returns the average of a list of prices.
- empty list → print "Error: empty list" and return None
- list containing something that is not a number → print the error type and message, return None

Test with: [415.2, 418.5, 412.8], [], [415.2, "418.5", 412.8]
"""

prices1 = [415.2, 418.5, 412.8]
prices2 = []
prices3 = [415.2, "418.5", 412.8]

def average_price(prices):
    try:
        return sum(prices)/len(prices)
    except ZeroDivisionError:
        print("Error: empty list")
        return None
    except TypeError as e:
        print(f"{type(e).__name__}: {e}")
        return None

print(average_price(prices1))
print(average_price(prices2))
print(average_price(prices3))





print("")
print("Task 3")
print("")

"""
Write pe_ratio(price, eps) that returns the P/E ratio (price / eps).
- price <= 0 → "Error: price must be positive, got <price>"
- eps == 0 → "Error: EPS is zero"
- eps < 0 → "Error: negative earnings, P/E not meaningful"
- any other error → print the error type and message
Return None on any error.

Test with: (420.5, 11.8), (-5, 11.8), (420.5, 0), (420.5, -2.1), ("420.5", 11.8)
"""

def pe_ratio(price, eps):
    try:                                                              # watch every line below for errors
        if price <= 0:                                                # True → raise | False → go to next check
            raise ValueError(f"price must be positive, got {price}")  # raise → skip everything below, go straight to except
        if eps < 0:                                                   # True → raise | False → go to next line
            raise ValueError(f"negative earnings, P/E not meaningful")  # raise → skip the return, go straight to except
        return price/eps                                              # reached only if no check raised; eps = 0 → Python raises ZeroDivisionError → except
    except ValueError as e:                                           # type ValueError? → my raise caught here (top to bottom)
        print(f"{type(e).__name__}: {e}")                             # name + my message
        return None
    except ZeroDivisionError as e:                                    # type ZeroDivisionError? → Python's own error from the division
        print(f"{type(e).__name__}: EPS is zero")
        return None
    except Exception as e:                                            # anything else (e.g. "420.5" <= 0 → TypeError), always last
        print(f"{type(e).__name__}: {e}")
        return None
print(pe_ratio(420.5, 11.8))
print(pe_ratio(-5, 11.8))
print(pe_ratio(420.5, 0))
print(pe_ratio(420.5, -2.1))
print(pe_ratio("420.5", 11.8))

#Rule: order except blocks from specific to general (by type).
#Order raise checks from basic to detailed (type, then length, then content), so that each check is safe to run.

print("")
print("Task 4")
print("")

"""
Write validate_ticker(ticker). A valid ticker:
- is a string of 1 to 6 characters
- contains only uppercase letters and digits
- starts with a letter
If invalid → raise ValueError with a message that includes the ticker.
If valid → print f"{ticker}: OK" and return True.

Test ALL of these, every test must run:
["MSFT", "TEL1L", "msft", "1ABC", "GOOGLEX", "AB-C", "", 123]
"""

def validate_ticker(ticker):
    if not isinstance(ticker, str):
        raise ValueError(f"{ticker} is not a string")
    if not (1 <= len(ticker) <= 6):
        raise ValueError(f"'{ticker}' number of characters is wrong")
    if not ticker.isupper():
        raise ValueError(f"{ticker} - wrong, should be uppercase")
    if not ticker.isalnum():
        raise ValueError(f"{ticker} is wrong, should be only numbers and letters")
    if not ticker[0].isalpha():
        raise ValueError(f"{ticker} - wrong, should start with the letter")
    print(f"{ticker}: OK")
    return True
test_sample = ["MSFT", "TEL1L", "msft", "1ABC", "GOOGLEX", "AB-C", "", 123]
for t in test_sample:
    try:
        validate_ticker(t)
    except ValueError as e:
        print(f"{type(e).__name__}: {e}")
    except Exception as e:
        print(f"{type(e).__name__}: {e}")


print("")
print("Task 5")
print("")

"""
Write load_closes(filepath) that reads a prices CSV (date,ticker,close) and returns a list of
close prices as floats.
- file not found → message, return None
- row with wrong number of columns → skip with a warning that shows the row number
- close not a number → skip with a warning that shows the row number
At the end print: "Loaded X prices. Skipped Y rows."

Then use your average_price() from Task 2 on the result and print the average.

Test with: prices.csv, prices_bad.csv, no_file.csv
"""



from pathlib import Path
def load_closes(filepath):
    close_prices = []
    loaded = 0
    skipped = 0
    try:
        with open (filepath, "r") as f:
            next(f)
            for i, line in enumerate(f, start=2):
                parts = line.strip().split(",")
                if len(parts) != 3:
                    print(f"Warning: row {i} - wrong number of columns")
                    skipped += 1
                    continue
                try:
                    price = float(parts[2])
                    close_prices.append(price)
                    loaded += 1
                except ValueError:
                    print(f"Warning: on {i} row close is not a number")
                    skipped += 1
                    continue
        print(f"Loaded {loaded} prices. Skipped {skipped} rows")
        return close_prices
    except FileNotFoundError as e:
        print(f"{type(e).__name__}: {e}")
        return None

closes = load_closes('/Users/denisceban/Python learning/prices.csv')
if closes is not None:
    print(f"Average close price is: {average_price(closes):.2f}")

closes2 = load_closes('/Users/denisceban/PyCharmMiscProject/prices_bad.csv')
if closes2 is not None:
    print(f"Average close price is: {average_price(closes2):.2f}")

closes3 = load_closes('/Users/denisceban/PyCharmMiscProject/no_file.csv')
if closes3 is not None:
    print(f"Average close price is: {average_price(closes3):.2f}")

