import random

from baseline import baseline
from fasterAlgo import faster


def random_instance(s, o, c, max_position):
    S = [random.randint(0, max_position) for _ in range(s)]
    R = [random.randint(0, 3) for _ in range(s)]

    O = []
    for _ in range(o):
        i = random.randrange(s)
        O.append(random.randint(S[i] - R[i], S[i] + R[i]))

    C = [random.randint(0, max_position) for _ in range(c)]
    return O, C, S, R


if __name__ == "__main__":
    random.seed(1)
    tests = 1000
    mismatches = 0

    for t in range(tests):
        s = random.randint(1, 8)
        o = random.randint(0, 5)
        c = random.randint(0, 6)
        O, C, S, R = random_instance(s, o, c, 15)

        slow_count, slow_choice = baseline(O, C, S, R)
        fast_count, fast_choice = faster(O, C, S, R)

        if slow_count != fast_count:
            mismatches += 1
            print("MISMATCH")
            print("O =", O)
            print("C =", C)
            print("S =", S)
            print("R =", R)
            print("baseline:", slow_count, "faster:", fast_count)

    print("tests run:", tests)
    print("mismatches:", mismatches)