

def count_checks(scores, target):
    """Linear search: return (index or -1, checks made)."""
    checks = 0


def same_score_pairs(scores):
    """Compare every pair of students once: return (pairs with the same score, checks)."""
    pairs = 0
    checks = 0
    return pairs, checks


# (given) A: the fastest way, with a dictionary. Read it after TODO 2.
def same_score_pairs_fast(scores):
    """Optimal: count how often each score was seen before (dictionary): n checks."""
    seen = {}
    pairs = 0
    for s in scores:
        pairs = pairs + seen.get(s, 0)
        seen[s] = seen.get(s, 0) + 1
    return pairs, len(scores)


# (given) B: two classes; class_b has twice as many students.
class_a = [45, 62, 78, 85, 91, 56, 73, 62]
class_b = class_a + [88, 45, 70, 99, 62, 81, 77, 50]
results = []
for scores in [class_a, class_b]:
    n = len(scores)
    best = count_checks(scores, scores[0])[1]
    missing = count_checks(scores, 100)[1]
    pairs, pair_checks = same_score_pairs(scores)
    fast_pairs, fast_checks = same_score_pairs_fast(scores)
    results.append((missing, pair_checks))
    print(f"{n} students: best search {best} check, missing score {missing} checks")
    print(f"  same-score pairs: {pairs} with {pair_checks} checks (every pair);"
          f" {fast_pairs} with {fast_checks} checks (dictionary)")
print()
print("From 8 to 16 students (x2):")
# TODO 3: results[0] holds (missing checks, pair checks) for 8 students and results[1]
#         for 16. Print how many times bigger each count got, with its Big-O, using the
#         labels missing-score search and same-score pairs. Round the pairs to 2 decimals.
#         Check: x 2.0 -> O(n) ... and x 4.29 -> O(n^2) ...
print("  dictionary version  : n checks -> O(n) time, O(n) extra space (the best way)")
