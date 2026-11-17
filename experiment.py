import random
import time

from baseline import baseline
from fasterAlgo import faster
from random_test import random_instance


def seconds_taken(algorithm, O, C, S, R):
    start = time.perf_counter()
    algorithm(O, C, S, R)
    return time.perf_counter() - start


if __name__ == "__main__":
    random.seed(7)
    repeats = 5

    print("sprinklers, baseline seconds, faster seconds")
    for s in [4, 8, 12, 16, 19, 21]:
        baseline_total = 0
        faster_total = 0
        for r in range(repeats):
            O, C, S, R = random_instance(s, 8, 12, 50)
            baseline_total += seconds_taken(baseline, O, C, S, R)
            faster_total += seconds_taken(faster, O, C, S, R)

        print(s, round(baseline_total / repeats, 4), round(faster_total / repeats, 6))

    print()
    print("sprinklers, faster seconds")
    for s in [250, 500, 1000, 2000, 4000]:
        faster_total = 0
        for r in range(repeats):
            O, C, S, R = random_instance(s, 40, 60, s)
            faster_total += seconds_taken(faster, O, C, S, R)

        print(s, round(faster_total / repeats, 4))