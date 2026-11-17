import random
import time

from baseline import baseline
from fasterAlgo import faster
from random_test import random_instance


if __name__ == "__main__":
    random.seed(7)

    print("sprinklers, baseline seconds, faster seconds")
    for s in [4, 8, 12, 16, 19, 21]:
        O, C, S, R = random_instance(s, 8, 12, 50)

        start = time.perf_counter()
        baseline(O, C, S, R)
        baseline_seconds = time.perf_counter() - start

        start = time.perf_counter()
        faster(O, C, S, R)
        faster_seconds = time.perf_counter() - start

        print(s, round(baseline_seconds, 4), round(faster_seconds, 6))

    print()
    print("sprinklers, faster seconds")
    for s in [250, 500, 1000, 2000, 4000]:
        O, C, S, R = random_instance(s, 40, 60, s)

        start = time.perf_counter()
        faster(O, C, S, R)
        faster_seconds = time.perf_counter() - start

        print(s, round(faster_seconds, 4))