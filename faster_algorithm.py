from baseline import make_intervals


def faster(O, C, S, R):
    if len(O) == 0:
        return 0, []

    intervals = make_intervals(S, R)
    return intervals


if __name__ == "__main__":
    O = [2, 11]
    C = [4, 8, 14]
    S = [3, 7, 12]
    R = [2, 2, 1]

    print(faster(O, C, S, R))
    print(faster([], C, S, R))