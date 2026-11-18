import random

import matplotlib.pyplot as plt

from experiment import seconds_taken
from fasterAlgo import faster
from baseline import baseline
from random_test import random_instance


if __name__ == "__main__":
    random.seed(7)
    repeats = 5
    sizes = [250, 500, 1000, 2000, 4000]
    faster_times = []

    for s in sizes:
        total = 0
        for r in range(repeats):
            O, C, S, R = random_instance(s, 40, 60, s)
            total += seconds_taken(faster, O, C, S, R)
        faster_times.append(total / repeats)

    plt.plot(sizes, faster_times, marker="o")
    plt.xlabel("Number of sprinklers")
    plt.ylabel("Average time (seconds)")
    plt.title("Faster algorithm: running time on large inputs")
    plt.grid(True)
    plt.savefig("faster_large.png", dpi=150)
    print("Saved faster_large.png")

    small_sizes = [4, 6, 8, 10, 12, 14, 16, 18, 20]
    baseline_small = []
    faster_small = []

    for s in small_sizes:
        baseline_total = 0
        faster_total = 0
        for r in range(repeats):
            O, C, S, R = random_instance(s, 8, 12, 50)
            baseline_total += seconds_taken(baseline, O, C, S, R)
            faster_total += seconds_taken(faster, O, C, S, R)
        baseline_small.append(baseline_total / repeats)
        faster_small.append(faster_total / repeats)

    plt.figure()
    plt.plot(small_sizes, baseline_small, marker="o", label="Baseline")
    plt.plot(small_sizes, faster_small, marker="s", label="Faster algorithm")
    plt.yscale("log")
    plt.xlabel("Number of sprinklers")
    plt.ylabel("Average time (seconds, log scale)")
    plt.title("Baseline vs faster algorithm on small inputs")
    plt.legend()
    plt.grid(True)
    plt.savefig("comparison_small.png", dpi=150)
    print("Saved comparison_small.png")