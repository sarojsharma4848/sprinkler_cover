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
    # sort splinkers from left to right
    sprinklers = [(intervals[i][0], intervals[i][1], i) for i in range(s)]
    sprinklers.sort()

    # best[i] = fewest wet cacti in a valid chain ending at sprinkler i.
    best = [None] * s
    # Previous[i] = the sprinkler just before i in that chain.
    previous = [None] * s

    for i in range(s):
        left, right, number = sprinklers[i]

        # check if the splinker i can be the first one to be switched on
        tree_on_left = False
        for tree in O:
            if tree < left:
                tree_on_left = True
                break

        if not tree_on_left:
            best[i] = cacti_count_in_range(C, left, right)

        for j in range(i):
            if best[j] is None:
                continue

            left_j, right_j, number_j = sprinklers[j]

            # skip overlapped sprinklers
            if left_j >= left or right_j >= right:
                continue

            # make sure that the orange tree shouldn't sit between i and j
            tree_in_gap = False
            for tree in O:
                if right_j < tree < left:
                    tree_in_gap = True
                    break
            if tree_in_gap:
                continue

            # count newly wet cacti to find additional cost for added splinkers
            new_wet = 0
            for cactus in C:
                if left <= cactus <= right and cactus > right_j:
                    new_wet += 1

            cost = best[j] + new_wet
            if best[i] is None or cost < best[i]:
                best[i] = cost
                previous[i] = j
    # splinker chain must cover the last orange tree 
    last_tree = max(O)
    fewest_wet_cacti = None
    last = None     # last splinker in the best chain so far

    for i in range(s):
        left, right, number = sprinklers[i]

        #skip if there's no valid chain or the splinker doens't cover the last tree
        if best[i] is None or right < last_tree:
            continue

        if fewest_wet_cacti is None or best[i] < fewest_wet_cacti:
            fewest_wet_cacti = best[i]
            last = i

        if fewest_wet_cacti is None:
            return None, None

    # Backtrack to list the sprinklers in the chain and return the fewest wet cacti
    optimal_sprinkler_choice = []
    while last is not None:
        # take the sprinkler at the 'last' position and pick out its third part, the original number we stored back
        optimal_sprinkler_choice.append(sprinklers[last][2])
        last = previous[last]       #step back to the sprinkler that came before in the chain

    optimal_sprinkler_choice.sort()

    return fewest_wet_cacti, optimal_sprinkler_choice


if __name__ == "__main__":
    O = [2, 11]
    C = [4, 8, 14]
    S = [3, 7, 12]
    R = [2, 2, 1]

    count, choice = faster(O, C, S, R)
    print("Sprinklers turned on (positions):", [S[i] for i in choice])
    print("Cacti watered:", count)