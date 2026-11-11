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

def baseline(O, C, S,R):
    intervals = make_intervals(S, R)
    s = len(intervals)
    fewest_wet_cacti = None
    optimal_sprinkler_choice = None

    for is_on in product([False, True], repeat=s):   #produces every combination of s on/off switches.
        selected = [intervals[i] for i in range(s) if is_on[i]]  #builds the list of intervals that are switched on

        all_trees_watered = True
        for tree in O:
            if not is_watered(tree, selected):
                all_trees_watered = False
                break

        #skips to the next combination when a tree is dry
        if not all_trees_watered:
            continue

        wet_cacti = 0
        for cactus in C:
            if is_watered(cactus, selected):
                wet_cacti += 1

        if fewest_wet_cacti is None or wet_cacti < fewest_wet_cacti:
            fewest_wet_cacti = wet_cacti
            optimal_sprinkler_choice = [i for i in range(s) if is_on[i]]    #saves the sprinkler numbers that are on

    return fewest_wet_cacti, optimal_sprinkler_choice    # returns least no. of cacti watered and combinatiob of sprinklers that are turned on

if __name__ == "__main__":
    O = [2, 11]
    C = [4, 8, 14]
    S = [3, 7, 12]
    R = [2, 2, 1]

    count, choice = baseline(O, C, S, R)
    print("Sprinklers turned on (positions):", [S[i] for i in choice])
    print("Cacti watered:", count)