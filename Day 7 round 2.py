print("")
print("Task 1")
print("")

"""
Write two functions:
- percent_change(old, new) returns the percentage change from old to new as a float.
  If old is 0, it prints "Error: old price is zero" and returns None.
- count_rows(filepath) returns the number of lines in a file.
  If the file does not exist, it prints "Error: <filepath> not found" and returns None.

Test each function with one input that works and one that fails.
The script must run to the end without crashing.
"""

def percent_change(old, new):
    try:
        return (new - old) / old
    except TypeError:
        print("Error: wrong type of values")
        return None
    except ZeroDivisionError:
        print("Error: old price is zero")
        return None
    except Exception as e:
        print(f"{type(e).__name__}: {e}")
        return None

print(percent_change(0.1,0.2))
print(percent_change(0,0.2))
print(percent_change('m',0.2))

print("")
def count_rows(filepath):
    try:
        lines = 0
        with open(filepath, "r") as f:
            for line in f:
                lines += 1
        return lines
    except FileNotFoundError as e:
        print(f"Error: {filepath} not found")
        return None
    except Exception as e:
        print(f"{type(e).__name__}: {e}")
        return None

print(count_rows("/Users/denisceban/PyCharmMiscProject/trades.csv"))
print(count_rows("/Users/denisceban/PyCharmMiscProject/trades.cs"))
print("")
print("Task 2")
print("")

"""
Write position_size(capital, risk_pct, entry, stop).

Formula: shares = (capital × risk_pct) / |entry − stop|, rounded DOWN to a whole number.
Return it as an int.

Handle with try/except inside the function:
- capital <= 0 → "Error: capital must be positive"
- risk_pct not between 0 and 0.05 (exclusive of 0, inclusive of 0.05) → "Error: risk_pct must be in (0, 0.05]"
- entry equal to stop → "Error: entry equals stop"
- any other error → print the exception type and message

Return None on any error.

Test with:
- (10000, 0.01, 2.50, 2.30) → a whole number of shares
- (10000, 0.10, 2.50, 2.30)
- (10000, 0.01, 2.50, 2.50)
- (-500, 0.01, 2.50, 2.30)
- (10000, 0.01, "2.50", 2.30)
"""



print("")
print("Task 3")
print("")

"""
Write validate_bond(isin, coupon, maturity, rating). The rules:
- isin: a string of exactly 12 characters. The first 2 characters are uppercase letters,
  and the remaining 10 are letters or digits.
- coupon: a number from 0 to 0.20 (both included)
- maturity: an integer from 1 to 50 (years)
- rating: one of "AAA", "AA", "A", "BBB", "BB", "B"

If invalid, raise ValueError with a message that INCLUDES THE BAD VALUE.
If valid, print:
Bond validated: LT0000123456 | coupon 4.50% | 10y | AA
and return True.

Test with 1 valid bond and at least 5 invalid ones (each rule broken at least once,
including one ISIN with a lowercase country code). Every test must run, even after an invalid one.
"""



print("")
print("Task 4")
print("")

"""
trades.csv (already created in PyCharmMiscProject):
date,ticker,side,shares,price
2026-02-02,TEL1L,BUY,500,2.21
2026-02-03,IGN1L,BUY,40,19.85
2026-02-04,TEL1L,SELL,200,2.27
2026-02-05,APG1L,BUY,300,2.54
2026-02-06,IGN1L,SELL,40,20.40
2026-02-09,LHV1T,BUY,150,3.62

Write load_trades(filepath) that returns a list of (date, ticker, side, shares, price) tuples,
where shares is an int and price is a float.

Handle:
- file not found → message, return None
- empty file → warning, return []
- a row with the wrong number of columns → skip it with a warning that shows the row number
- side not BUY or SELL → skip it with a warning
- shares not a whole number → skip it with a warning
- price not a number → skip it with a warning

At the end, print:
Loaded 6 trades. Skipped 0 rows.
Total bought: €2,xxx.xx | Total sold: €1,xxx.xx
(Total = shares × price, summed separately for BUY and SELL, over loaded trades only.)

Test with:
1. trades.csv
2. a path that doesn't exist
3. trades_bad.csv: create it yourself, with at least 4 broken rows, one for each skip rule
"""


