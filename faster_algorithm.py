from baseline import make_intervals

def cacti_count_in_range(cacti, low, high):
    count = 0
    for x in cacti:
        if low <= x <= high:
            count += 1
    return count

def faster(O, C, S, R):
    # no orange, no need to water the plants
    if len(O) == 0:
        return 0, []

    intervals = make_intervals(S, R)

    s = len(intervals)
    sprinklers = [(intervals[i][0], intervals[i][1], i) for i in range(s)]
    sprinklers.sort()

    best = [None] * s
    for i in range(s):
        left, right, number = sprinklers[i]

        tree_on_left = False
        for tree in O:
            if tree < left:
                tree_on_left = True
                break

        if not tree_on_left:
            best[i] = cacti_count_in_range(C, left, right)
    return best


if __name__ == "__main__":
    O = [2, 9]
    C = [4, 6, 12]
    S = [7, 3, 5, 10]
    R = [5, 2, 1, 2]

    print(faster(O, C, S, R))
    print(faster([], C, S, R))