import random

from baseline import baseline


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
    O, C, S, R = random_instance(4, 3, 4, 15)
    print("O =", O)
    print("C =", C)
    print("S =", S)
    print("R =", R)
    print("Baseline answer:", baseline(O, C, S, R))