# DSCM4L5 After Class Project: Least Common Multiple (starter)
# How to run: python3 lcm.py, or paste into one Google Colab cell and press Run.
# Lines marked (given) are done for you. Your job is TODO 1 to TODO 3. Do them in order.
# Each TODO ends with a Check line: run the file after every TODO and compare.
# Errors appear at the bottom of the output; the last line names the problem.
# If the program never stops, press Ctrl+C (Colab: the Stop button).
# Two buses leave the station together. One leaves every a minutes, the other
# every b minutes. When do they leave together again?


def gcd(a, b):
    """Euclid's algorithm: replace (a, b) with (b, a % b) until b is 0."""
    # TODO 1: Euclid's algorithm from class: while b is not 0, replace (a, b) with
    #         (b, a % b). The return line below is given.
    #         Check: gcd(12, 18) is 6 (print it once to test, then remove the print).
    return a


def lcm(a, b):
    """Smallest number that both a and b divide exactly (a and b are 1 or more)."""
    # TODO 2: Use the GCD to work out the LCM (see Hints if stuck). Divide before you
    #         multiply so the numbers stay small.
    #         Check: every 12 and every 18 minutes: together again after 36 minutes.
    return 0  # (given) placeholder: delete this line when you write TODO 2


def together_times(a, b, how_many):
    """The first how_many times (in minutes) when both buses leave together."""
    step = lcm(a, b)
    times = []
    # TODO 3: Fill the list times with the first how_many shared times: step, 2 * step,
    #         3 * step, ... up to how_many times step: add each one to times.
    #         Check: next 4 times: [36, 72, 108, 144]
    return times


# (given) A: the demo bus gaps, then two gaps you type (Enter = finish).
for a, b in [(12, 18), (10, 15), (7, 5), (20, 80)]:
    print(f"Every {a} and every {b} minutes: together again after {lcm(a, b)} minutes;"
          f" next 4 times: {together_times(a, b, 4)}")

print()
try:
    text = input("Type two bus gaps in minutes, like 12 18 (or press Enter to finish): ")
except EOFError:
    text = ""
parts = text.split()
if not parts:
    print("No gaps typed: demo only.")
elif len(parts) != 2 or not all(p.isdecimal() and len(p) <= 6 and int(p) > 0 for p in parts):
    print("Please type two whole numbers of minutes, each from 1 to 999999.")
else:
    a, b = int(parts[0]), int(parts[1])
    print(f"Every {a} and every {b} minutes: together again after {lcm(a, b)} minutes.")
print("Time: O(log min(a, b)) for gcd and lcm. Extra space: O(1).")
