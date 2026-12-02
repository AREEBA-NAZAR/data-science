
def find_seat(seats, target):
    """Binary search with a loop. Returns (index or -1, checks)."""
    low, high, checks = 0, len(seats) - 1, 0


def find_seat_recursive(seats, target, low, high, depth):
    """Binary search that calls itself on one half. Returns (index or -1, depth)."""
    if low > high:  # (given) B: base case, nothing left to search
        return -1, depth
    mid = (low + high) // 2

    return -1, 0

seats = [101, 104, 108, 112, 115, 120, 125, 130, 135, 140, 145, 150]
print("Free seats:", seats)
for target in [130, 101, 150, 133]:
    index, checks = find_seat(seats, target)
    rindex, depth = find_seat_recursive(seats, target, 0, len(seats) - 1, 1)
    if index == -1:
        print("Seat", target, ": not free   loop checks =", checks, "  recursion depth =", depth)
    else:
        print("Seat", target, ": index", index, "  loop checks =", checks, "  recursion depth =", depth)
print("Same answers with", len(seats), "seats. Loop: O(log n) time, O(1) extra space.")
print("Recursion: O(log n) time, O(log n) extra space (one waiting call per halving).")
print("Empty coach:", find_seat([], 120), find_seat_recursive([], 120, 0, -1, 1))
