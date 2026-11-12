from baseline import make_intervals


def faster(O, C, S, R):
    # no orange, no need to water the plants
    if len(O) == 0:
        return 0, []

    intervals = make_intervals(S, R)

    s = len(intervals)
    sprinklers = [(intervals[i][0], intervals[i][1], i) for i in range(s)]
    sprinklers.sort()
    return sprinklers


if __name__ == "__main__":
    O = [2, 11]
    C = [4, 8, 14]
    S = [3, 7, 12]
    R = [2, 2, 1]

    print(faster(O, C, S, R))
    print(faster([], C, S, R))