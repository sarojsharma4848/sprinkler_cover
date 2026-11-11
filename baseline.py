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
    print(intervals)
    print(is_watered(2, intervals))
    print(is_watered(10, intervals))
    print(is_watered(11, intervals))