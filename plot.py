import random

import matplotlib.pyplot as plt

from experiment import seconds_taken
from fasterAlgo import faster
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