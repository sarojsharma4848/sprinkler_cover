from itertools import product

def make_intervals(S, R):
    """Turn sprinkler positions and radius into (left, right) intervals."""
    intervals = []
    for position, radius in zip(S, R):
        intervals.append((position - radius, position + radius))
    return intervals

def is_watered(x, chosen_sprinklers):
    """Return True if point x lies inside at least one chosen interval for sprinklers."""
    for left, right in chosen_sprinklers:
        if left <= x <= right:
            return True
    return False

if __name__ == "__main__":
    S = [3, 7, 12]
    R = [2, 2, 1]
    intervals = make_intervals(S, R)
    s = len(intervals)
    for is_on in product([False, True], repeat=s):   #produces every combination of s on/off switches.
        selected = [intervals[i] for i in range(s) if is_on[i]]  #builds the list of intervals that are switched on
        print(is_on, selected)