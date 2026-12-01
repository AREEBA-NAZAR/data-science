# DSCM4L2 Activity 3: Loop Complexity (complete program)
# How to run: python3 loop_complexity.py, or paste the whole file into one
#   Google Colab cell and press Run. No other files and no installs are needed.
# Four loop shapes count how many times their innermost line runs. We grow n by
# x10 and look at the steps: about x10 means O(n), about x100 means O(n^2).


def two_loops_in_a_row(n):
    steps = 0
    for i in range(n):
        steps = steps + 1
    for j in range(n):
        steps = steps + 1
    return steps


def loop_inside_loop(n):
    steps = 0
    for i in range(n):
        for j in range(n):
            steps = steps + 1
    return steps


def fixed_inner_loop(n):
    steps = 0
    for i in range(n):
        for j in range(5):
            steps = steps + 1
    return steps


def triangle_loop(n):
    steps = 0
    for i in range(n):
        for j in range(i + 1):
            steps = steps + 1
    return steps


shapes = [("two loops in a row", two_loops_in_a_row), ("loop inside loop", loop_inside_loop),
          ("inner loop runs 5 times", fixed_inner_loop), ("inner loop runs i + 1 times", triangle_loop)]
print("shape                        n=10   n=100    n=1000  100->1000  Big-O")
for name, shape in shapes:
    steps_10, steps_100, steps_1000 = shape(10), shape(100), shape(1000)
    ratio = steps_1000 / steps_100 if steps_100 > 0 else 0
    if ratio < 30:
        label = "O(n)"
    else:
        label = "O(n^2)"
    print(f"{name:<27} {steps_10:>5} {steps_100:>7} {steps_1000:>9}  x{ratio:>7.1f}  {label}")
print()
print("Loops in a row add (n + n = 2n). Loops inside loops multiply (n x n),")
print("unless the inner loop runs a fixed number of times (5 x n is still O(n)).")
