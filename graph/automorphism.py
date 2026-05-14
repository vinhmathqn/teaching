# library
import numpy as np
import math
from itertools import permutations

# functions
def gen_random_matrix(n):
    return np.random.randint(0, 2, size=(n, n))

def gen_perm_matrix(n):
    P = []
    for p in permutations(range(n)):
        m = np.zeros((n, n), dtype=int)
        for i, j in enumerate(p):
            m[i, j] = 1
        P.append(m)
    return P

def count_image(M):
    n, S = M.shape[0], set()
    for p in permutations(range(n)):
        m = M[np.ix_(p, p)].tobytes()
        S.add(m)
    return len(S)

def list_aut(M):
    n, S, c = M.shape[0], set(), 1
    for p in permutations(range(n)):
        S.add(M[np.ix_(p, p)].tobytes())
    S = list(S)
    for i in range(len(S)):
        n = int(np.sqrt(len(S[i]) // np.dtype(np.int64).itemsize))
        m = np.frombuffer(S[i], dtype=np.int64).reshape(n, n)
        print(c, m)
        c += 1

def count_aut(M):
    print(M)
    n, k = M.shape[0], count_image(M)
    print(f"\n#image = {k}  |  #aut = {math.factorial(n) / k}")

# execution
M = np.array([[1, 1, 1, 1, 1, 0], [1, 1, 1, 0, 1, 1], [1, 1, 1, 1, 0, 1], [1, 0, 1, 1, 1, 1], [1, 1, 0, 1, 1, 1], [0, 1, 1, 1, 1, 1]])
count_aut(M)
