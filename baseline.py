def make_intervals(S, R):
    """Turn sprinkler positions and radius into (left, right) intervals."""
    intervals = []
    for position, radius in zip(S, R):
        intervals.append((position - radius, position + radius))
    return intervals


if __name__ == "__main__":
    S = [3, 7, 12]
    R = [2, 2, 1]
    print(make_intervals(S, R))