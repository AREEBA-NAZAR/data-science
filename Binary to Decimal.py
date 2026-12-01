# DSCM4L4 After Class Project: Binary to Decimal (starter)
# How to run: python3 binary_to_decimal.py, or paste into one Google Colab cell and press Run.
# Lines marked (given) are done for you. Your job is TODO 1 to TODO 2. Do them in order.
# Each TODO ends with a Check line: run the file after every TODO and compare.
# Errors appear at the bottom of the output; the last line names the problem.
# A binary number uses only 0 and 1. Read it from left to right: for every digit,
# double the value so far and add the digit. 1101 -> 1, 3, 6, 13.


def binary_to_decimal(bits):
    """Return (value, steps), or (None, 0) if bits is empty or has a digit other than 0 or 1."""
    bits = bits.strip()
    if bits == "":
        return None, 0
    value = 0
    steps = 0
    for digit in bits:
        # TODO 1: If digit is not 0 or 1, send back None, 0 straight away.
        #         Check: '1012' is not a binary number.
        # TODO 2: Double value and add this digit (turned into a number) to it.
        #         Check: 1101 -> 13, 010 -> 2, 11111111 -> 255.
        steps = steps + 1
    return value, steps


# (given) A: six test codes, including two that are not binary.
for bits in ["1101", "010", "1000", "11111111", "1012", ""]:
    value, steps = binary_to_decimal(bits)
    if value is None:
        print(f"  '{bits}' is not a binary number (use only 0 and 1)")
    else:
        print(f"{bits:>12} -> {value:<4} steps = {steps}")
print()
print("Time: O(L) for L binary digits (one step per digit). Extra space: O(1).")
