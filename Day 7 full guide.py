"""
DAY 7: ERROR HANDLING, FULL GUIDE
Run this file: every example prints what it does. Read the comments from top to bottom.

Video (general picture, ~1h): CS50P Lecture 3, "Exceptions"
https://youtu.be/LW7g1169v7w        (course page: https://cs50.harvard.edu/python/2022/weeks/3/)

CONTENTS
 0. The big picture: what an error is
 1. How Python reads try / except (step by step)
 2. Error types: where they come from and how to tell them apart
 3. The tools: try, except, as e, else, finally, raise, return None
 4. THE DECISION GUIDE: which tool in which situation   ← the "logic" part
 5. Truthiness trap: if x vs if x == 0                    ← your Task 1 bug
 6. Pattern A: a function that handles its own errors
 7. Pattern B: your own raise + several excepts
 8. Pattern C: a validator (raise) + a caller (catch)
 9. Pattern D: a row-by-row file loader (skip bad rows)
10. Common mistakes (yours from Day 7)
11. Checklist before writing any task
"""


# =====================================================================
# 0. THE BIG PICTURE: WHAT AN ERROR IS
# =====================================================================
"""
An error (exception) = Python hits a line it cannot do.
Without handling, Python STOPS the whole program and prints a red traceback.

    price = float("N/A")     # ValueError → program dies here, nothing below runs

In finance code this is bad: one bad row in a 10,000-row file should not kill the
whole analysis. Error handling = deciding IN ADVANCE what to do when a line fails:
    - give back "no result" (None)
    - print a warning and skip the row
    - stop and report a clear message

Analogy: a trading desk.
    try    = "do the trade"
    except = "if the trade fails, here is the plan B"
    raise  = a risk manager stopping a trade that is technically possible but breaks the rules
"""


# =====================================================================
# 1. HOW PYTHON READS TRY / EXCEPT
# =====================================================================
print("\n=== 1. How Python reads try/except ===")

def to_price(text):
    try:                               # ① "watch the lines below"
        print("  converting", text)    # ② runs
        price = float(text)            # ③ fails for "N/A" → JUMP to except
        print("  converted OK")        # ④ SKIPPED if ③ failed
        return price                   # ⑤ SKIPPED if ③ failed
    except ValueError:                 # ⑥ type matches? → yes → run this block
        print("  not a number")
        return None

print(to_price("415.20"))   # ①②③④⑤ → 415.2
print(to_price("N/A"))      # ①②③ → ⑥ → None
"""
Step  | "415.20"                 | "N/A"
①     | enter try                | enter try
②     | print                    | print
③     | float works              | float FAILS → error object created → leave try
④⑤    | run, return 415.2        | SKIPPED
⑥     | never checked            | ValueError? yes → print, return None

Rules:
- Lines BEFORE the failing line already ran. Lines AFTER it in try never run.
- No error → except blocks are ignored completely.
- An error whose type matches NO except block → program still crashes.
"""


# =====================================================================
# 2. ERROR TYPES
# =====================================================================
print("\n=== 2. Error types ===")
"""
WHO creates the error?
  a) PYTHON, by itself: when a line is impossible (divide by 0, float("abc"), missing file)
  b) YOU, with raise: when a line is possible but breaks YOUR rules (price -5, ticker "msft")

Common types:
  ValueError         right type, bad value        float("N/A"), int("2.5"), math.sqrt(-1)
  TypeError          wrong type / wrong call      "420" + 5, len(3.5), func() missing args
  ZeroDivisionError  dividing by 0                 100 / 0
  FileNotFoundError  file does not exist           open("nope.csv")
  IndexError         list position doesn't exist   prices[10] with 7 items
  KeyError           dict key doesn't exist        portfolio["TSLA"]
  AttributeError     method doesn't exist on it    [1, 2].mean(), 5.isalpha()
  NameError          variable never defined        prcie (typo)
  Exception          parent of all the above → catches any of them

QUICK TEST, ValueError vs TypeError:
  "Would ANOTHER value of the SAME type work?"
     yes → ValueError   (float("N/A") fails, float("415.2") works: both strings)
     no  → TypeError    ("420" + 5 fails whatever text you use)

Cash machine: TypeError = a banana in the card slot; ValueError = a real card, wrong PIN.
"""
tests = ['float("N/A")', '"420" + 5', '100 / 0', '[1, 2][5]', '{"MSFT": 1}["TSLA"]', '(5).isalpha()']
for code in tests:
    try:
        eval(code)                                   # eval = run the text as code (just for this demo)
    except Exception as e:
        print(f"  {code:22} → {type(e).__name__}: {e}")


# =====================================================================
# 3. THE TOOLS
# =====================================================================
print("\n=== 3. The tools ===")
# --- 3.1 except SomeType: catch ONLY that type -----------------------
# Always name the type. A bare `except:` also hides typos and real bugs.

# --- 3.2 as e: keep the error object ---------------------------------
try:
    float("N/A")
except ValueError as e:              # e = the error object, holds the message
    print("  message:", e)           # could not convert string to float: 'N/A'
    print("  type:", type(e).__name__)  # ValueError
# e is deleted automatically after the except block.

# --- 3.3 several except blocks: checked TOP to BOTTOM ----------------
def weight(value, total):
    try:
        return value / total
    except ZeroDivisionError:             # specific first
        print("  total is zero")
    except (TypeError, ValueError) as e:  # a tuple = "either of these"
        print(f"  bad input → {type(e).__name__}: {e}")
    except Exception as e:                # catch-all ALWAYS LAST
        print(f"  unexpected → {type(e).__name__}: {e}")
    return None                           # reached only after an except

print(weight(5000, 20000))   # 0.25
print(weight(5000, 0))       # total is zero → None
print(weight("5000", 20000)) # TypeError → None
# If Exception were FIRST, it would catch everything and the specific blocks would never run.

# --- 3.4 else: runs ONLY if try had NO error -------------------------
# --- 3.5 finally: runs ALWAYS (error or not) -------------------------
for text in ["415.20", "N/A"]:
    try:
        p = float(text)
    except ValueError:
        print(f"  {text}: bad")
    else:
        print(f"  {text}: good → {p}")   # the "success" code
    finally:
        print(f"  {text}: checked")      # cleanup / logging, every time

# --- 3.6 raise: create an error yourself -----------------------------
# Python thinks a price of -5 is fine. Your rule says no → you make it an error.
def check_price(price):
    if price <= 0:
        raise ValueError(f"price must be > 0, got {price}")   # function STOPS here
    return price

try:
    check_price(-5)
except ValueError as e:
    print("  caught:", e)
"""
raise ValueError("message")
      ^^^^^^^^^^ TYPE: must already exist (ValueError, TypeError, ...)
                 ^^^^^^^^^ MESSAGE: your own text, travels inside the object

except matches ONLY the TYPE. It never sees your if-condition.
A raise is caught only if it happens INSIDE a try (here, or in the code that called the function).
A raise inside an except block → nothing catches it → crash.
"""

# --- 3.7 return None: "no result" ------------------------------------
# Convention: a function that failed returns None. The CALLER must check it:
result = weight(5000, 0)
if result is not None:          # never loop over or do maths with None
    print(f"  weight = {result:.2%}")
else:
    print("  no weight calculated")


# =====================================================================
# 4. THE DECISION GUIDE: WHICH TOOL IN WHICH SITUATION
# =====================================================================
"""
Ask 3 questions every time.

QUESTION 1: Does PYTHON detect the problem by itself?
  Run the line in your head with the bad input. Does Python crash?

  YES (100/0, float("abc"), open("missing.csv"), "2.5" * 3.1, int("2.5"))
     → no if-check needed. Put the line in try, catch that type.

  NO (price = -5, risk = 0.5, ticker = "msft", side = "HOLD", std = 0.0000000001)
     → Python happily continues. YOU must check with if:
          inside a function that should report it → raise ValueError(...)
          inside a loop over rows                 → print warning + continue

QUESTION 2: WHO should deal with the problem?

  The function itself can handle it (it knows what to do: print + return None)
     → try/except INSIDE the function.                       (Pattern A, B)

  The function only checks; the caller decides what to do (skip trade, ask user, log)
     → function raises, NO try inside; caller wraps the CALL in try/except. (Pattern C)

QUESTION 3: Stop or continue?

  One bad item should stop everything (bad settings, wrong file path)
     → return None / raise.

  Many items, bad ones should be skipped (rows of a file, list of test cases)
     → the try sits INSIDE the loop; on error: warn, count, continue.  (Pattern D)

Two extra rules:
  - Several problems need different messages → give each a different error type
    (or check it with if before the line where Python would crash).
  - Two problems that would produce the SAME Python error (both give ZeroDivisionError)
    → separate them with an if-check BEFORE that line.
"""

# Demo of question 1. Same function, two kinds of problems:
print("\n=== 4. Decision guide demo ===")
def dividend_yield(dividend, price):
    try:
        if price < 0:                                  # Python would NOT crash on -20 → I check
            raise ValueError(f"negative price {price}")
        return dividend / price                        # Python WILL crash on 0 → I just catch
    except ZeroDivisionError:
        print("  Error: price is zero")
    except ValueError as e:
        print(f"  Error: {e}")
    except TypeError as e:                             # Python WILL crash on "1.2" / 20 → catch
        print(f"  Error: wrong type → {e}")
    return None

print(dividend_yield(1.2, 24.0))    # 0.05
print(dividend_yield(1.2, 0))       # Python detects → ZeroDivisionError
print(dividend_yield(1.2, -20))     # Python doesn't detect → my raise
print(dividend_yield("1.2", 24.0))  # Python detects → TypeError


# =====================================================================
# 5. TRUTHINESS TRAP: if x  vs  if x == 0
# =====================================================================
print("\n=== 5. Truthiness ===")
"""
`if` doesn't check types. It asks: "is this value True-ish or False-ish?"

False-ish values: 0, 0.0, "", [], {}, None, False
Everything else is True-ish: 5, -3, 0.01, "abc", [0], "0"

So:
    if float(old):       means "if old is NOT zero". It's NOT "if old is a number"
    if not float(old):   means "if old IS zero"
    if prices:           means "if the list is not empty"

To check a TYPE, use isinstance(x, (int, float)).
To check a VALUE, compare explicitly: x == 0, x <= 0, len(x) == 0.
Explicit is clearer and safer than relying on truthiness.
"""
for v in [0, 0.0, 0.05, -3, "", "0", [], [0], None]:
    print(f"  {repr(v):6} → {'True-ish' if v else 'False-ish'}")
print("  isinstance(2.5, (int, float)) →", isinstance(2.5, (int, float)))
print("  isinstance('2.5', (int, float)) →", isinstance("2.5", (int, float)))

"""
not + and:
    not A and B       = (not A) and B      ← not flips ONLY A
    not (A and B)     = "not all of them are true" = "at least one is false"
For "invalid if any rule fails" → if not (rule1 and rule2 and rule3): raise ...
"""

"""
Floats and == 0:
    0.1 + 0.1 + 0.1 == 0.3  → False (0.30000000000000004)
For "is it zero?" with calculated floats → abs(x) < 1e-10
"""
print("  0.1+0.1+0.1 == 0.3 →", 0.1 + 0.1 + 0.1 == 0.3)
print("  abs((0.1+0.1+0.1) - 0.3) < 1e-10 →", abs((0.1 + 0.1 + 0.1) - 0.3) < 1e-10)


# =====================================================================
# 6. PATTERN A: A FUNCTION THAT HANDLES ITS OWN ERRORS
# =====================================================================
print("\n=== 6. Pattern A ===")
"""
Use when: the function can decide itself what to do on failure (message + None).
Shape:
    def f(...):
        try:
            return <the work>
        except SpecificError:
            print("Error: ...")
            return None
"""
def read_first_line(filepath):
    try:
        with open(filepath, "r") as f:
            return f.readline().strip()        # return the result (don't print it here)
    except FileNotFoundError:
        print(f"  Error: {filepath} not found")
        return None

header = read_first_line("prices.csv")          # store the result...
print("  header:", header)                      # ...then print it
read_first_line("nope.csv")                     # error case: message printed inside

# Counting things in a loop → the return goes AFTER the loop:
def count_positive(returns):
    count = 0
    for r in returns:
        if r > 0:
            count += 1
    return count                                 # NOT inside the for (that would stop at row 1)
print("  positive days:", count_positive([0.01, -0.02, 0.005, 0.003]))


# =====================================================================
# 7. PATTERN B: YOUR OWN RAISE + SEVERAL EXCEPTS
# =====================================================================
print("\n=== 7. Pattern B ===")
"""
Use when: one calculation can fail in several ways, each needs its own message.
Order inside try: CHECK first (if + raise), then CALCULATE.
"""
def cagr(start_value, end_value, years):
    """Compound annual growth rate: (end/start)^(1/years) - 1"""
    try:
        if start_value <= 0 or end_value <= 0:                     # rule 1: Python wouldn't stop -5
            raise ValueError(f"values must be positive, got {start_value}, {end_value}")
        return (end_value / start_value) ** (1 / years) - 1         # years=0 → Python raises ZeroDivisionError
    except ZeroDivisionError:
        print("  Error: years cannot be zero")
    except ValueError as e:
        print(f"  Error: {e}")
    except Exception as e:                                           # anything else ("10" years...)
        print(f"  {type(e).__name__}: {e}")
    return None

print(cagr(10000, 16105.1, 5))      # ≈ 0.10 (10% a year)
print(cagr(10000, 16105.1, 0))      # ZeroDivisionError branch
print(cagr(-10000, 16105.1, 5))     # my raise → ValueError branch
print(cagr(10000, 16105.1, "5"))    # TypeError → catch-all branch

# Rounding down to a whole number (useful for shares, contracts, lots):
import math
print("  math.floor(152.9) =", math.floor(152.9), "| int(152.9) =", int(152.9))
# math.floor always goes down; int() cuts the decimals (same for positive numbers).


# =====================================================================
# 8. PATTERN C: VALIDATOR (RAISE) + CALLER (CATCH)
# =====================================================================
print("\n=== 8. Pattern C ===")
"""
Use when: a function only CHECKS input. It doesn't know what the program should do
with bad input, so it raises and lets the caller decide.
  - validator: if-checks + raise, NO try inside, return True at the end
  - caller: try around the CALL; try INSIDE the loop so every test runs
"""
def validate_fx_quote(pair, bid, ask):
    if not (isinstance(pair, str) and len(pair) == 6 and pair.isalpha() and pair.isupper()):
        raise ValueError(f"invalid pair '{pair}'")
    if not (isinstance(bid, (int, float)) and bid > 0):
        raise ValueError(f"invalid bid {bid}")
    if not ask > bid:
        raise ValueError(f"ask {ask} must be above bid {bid}")
    print(f"  Quote OK: {pair} {bid:.4f}/{ask:.4f}")    # reached only if nothing raised
    return True

quotes = [
    ("EURUSD", 1.0842, 1.0844),   # valid
    ("eurusd", 1.0842, 1.0844),   # lowercase
    ("EURUSD", -1.08, 1.0844),    # negative bid
    ("EURUSD", 1.0844, 1.0842),   # ask below bid
    ("EUR/USD", 1.08, 1.09),      # 7 chars + symbol
]
for pair, bid, ask in quotes:
    try:
        validate_fx_quote(pair, bid, ask)
    except ValueError as e:
        print(f"  Rejected: {e}")

"""
Useful string checks (each returns True/False, never converts):
  s.isupper()   all letters uppercase (ignores digits!)   "MSFT1".isupper() → True
  s.isalpha()   only letters                              "MSFT1".isalpha() → False
  s.isdigit()   only digits                               "000123".isdigit() → True
  s.isalnum()   only letters or digits                    "LT00012".isalnum() → True
  s[:2]         first 2 characters                        "LT0001"[:2] → "LT"
  s[2:]         everything from position 2                "LT0001"[2:] → "0001"
  x in ("A", "B")   one of the allowed values
"""
print("  'LT0001'[:2] =", "LT0001"[:2], "| 'LT0001'[2:] =", "LT0001"[2:], "| 'LT0001'.isalnum() =", "LT0001".isalnum())


# =====================================================================
# 9. PATTERN D: ROW-BY-ROW FILE LOADER
# =====================================================================
print("\n=== 9. Pattern D ===")
"""
Use when: reading many rows; bad rows must be skipped, good rows kept.
  - outer try: only for things that fail ONCE (the file is missing)
  - inside the loop, per row:
        1) split, check the column count yourself  → warn, count, continue
        2) checks Python does NOT do (allowed values, > 0) → warn, count, continue
        3) conversions Python DOES check (float, int) → small try/except → warn, count, continue
        4) only rows that passed everything reach the append
  - never raise for a bad row: raise would stop the whole file
"""
# create a demo file (Day 6 skill) so this example is self-contained
with open("demo_dividends.csv", "w") as f:
    f.write("date,ticker,dividend,shares\n")
    f.write("2026-03-02,TEL1L,0.08,500\n")
    f.write("2026-03-05,IGN1L\n")                  # missing columns
    f.write("2026-03-09,APG1L,abc,300\n")          # dividend not a number
    f.write("2026-03-12,SAB1L,0.30,12.5\n")        # shares not whole
    f.write("2026-03-16,LHV1T,-0.05,150\n")        # negative dividend
    f.write("2026-03-20,IGN1L,0.69,40\n")

def load_dividends(filepath):
    rows = []
    skipped = 0
    try:
        with open(filepath, "r") as f:
            next(f, None)                                    # skip header (None → no crash if empty)
            for i, line in enumerate(f, start=2):
                parts = line.strip().split(",")
                # 1) structure: I check it
                if len(parts) != 4:
                    print(f"  Warning: row {i} has {len(parts)} columns: {line.strip()}")
                    skipped += 1
                    continue
                date, ticker, div_text, shares_text = parts  # unpacking: safe now, 4 parts guaranteed
                # 3) conversions: Python checks them
                try:
                    dividend = float(div_text)
                    shares = int(shares_text)                # int("12.5") → ValueError too
                except ValueError as e:
                    print(f"  Warning: row {i} bad number → {e}")
                    skipped += 1
                    continue
                # 2) business rule: Python doesn't check it
                if dividend <= 0:
                    print(f"  Warning: row {i} dividend must be positive: {dividend}")
                    skipped += 1
                    continue
                # 4) only good rows get here
                rows.append((date, ticker, dividend, shares))
    except FileNotFoundError:
        print(f"  Error: {filepath} not found")
        return None

    if len(rows) == 0 and skipped == 0:
        print(f"  Warning: {filepath} is empty")
        return []

    total = sum(div * sh for _, _, div, sh in rows)   # _ = "I don't need this value"
    print(f"  Loaded {len(rows)} rows. Skipped {skipped} rows.")
    print(f"  Total dividends: €{total:,.2f}")       # , = thousands separator
    return rows

print(load_dividends("demo_dividends.csv"))
print(load_dividends("missing.csv"))
"""
Two ways to sum by category (e.g. only some rows):
    total_a = 0
    for date, ticker, div, sh in rows:
        if ticker == "IGN1L":
            total_a += div * sh
or with a comprehension:
    total_a = sum(div * sh for date, ticker, div, sh in rows if ticker == "IGN1L")
"""


# =====================================================================
# 10. COMMON MISTAKES (yours from Day 7)
# =====================================================================
"""
 1. return inside a for loop             → stops after the first row
 2. return print(x)                      → returns None (print gives back None)
 3. calling a function and not printing/storing the result → "nothing printed"
 4. looping over a None result           → TypeError: check `is not None` first
 5. not A and B   instead of  not (A and B)
 6. if float(x):  thinking it checks the type → it checks "is not zero"
 7. .upper() (converts) instead of .isupper() (checks)
 8. split() instead of split(",") for CSV rows
 9. raise for a bad row in a loop        → stops the whole file; use continue
10. raise inside an except block         → not caught → crash
11. float == 0                           → use abs(x) < 1e-10
12. bare except:                         → name the type (or `except Exception as e` LAST)
13. all tests in ONE try                 → only the first failing test runs
"""


# =====================================================================
# 11. CHECKLIST BEFORE WRITING ANY TASK
# =====================================================================
"""
For each bad input listed in the task, write in a comment:
   input → does Python crash by itself? (yes: which type?)  → catch it
                                         (no)               → if + raise / if + continue
   who handles it? the function (try inside) or the caller (try around the call)
   stop or skip? (single value: return None | many rows: continue)

Then:
   1. write the "happy path" first (correct input works)
   2. add the checks/excepts one by one, testing each with a bad input
   3. make sure the script runs to the END after every bad test
"""
print("\n=== Done: every example ran without crashing ===")
