from collections import deque
from pulp import LpVariable, LpProblem, LpInteger, LpMinimize, PULP_CBC_CMD, value, LpBinary, lpSum
import sys
import os
from collections import defaultdict
os.chdir(os.path.dirname(__file__))
sys.setrecursionlimit(5000)


def reader():
  return open(f"input.txt", 'r').read().splitlines()


def part1():
  r = list(map(list, reader()))

  while True:
    updates = 0
    for i in range(len(r)):
      for j in range(len(r[i])):
        if r[i][j] == '.':
          F = set()
          I = set()
          if i + 1 in range(len(r)) and r[i + 1][j] in {'|', 'L', 'J'}:
            F.add((1, 0))
          elif i + 1 not in range(len(r)) or r[i + 1][j] in {'#', '-', 'F', '7'}:
            I.add((1, 0))
          if i - 1 in range(len(r)) and r[i - 1][j] in {'|', 'F', '7'}:
            F.add((-1, 0))
          elif i - 1 not in range(len(r)) or r[i - 1][j] in {'#', '-', 'J', 'L'}:
            I.add((-1, 0))
          if j + 1 in range(len(r[i])) and r[i][j + 1] in {'-', 'J', '7'}:
            F.add((0, 1))
          elif j + 1 not in range(len(r[i])) or r[i][j + 1] in {'#', '|', 'F', 'L'}:
            I.add((0, 1))
          if j - 1 in range(len(r[i])) and r[i][j - 1] in {'-', 'F', 'L'}:
            F.add((0, -1))
          elif j - 1 not in range(len(r[i])) or r[i][j - 1] in {'#', '|', 'J', '7'}:
            I.add((0, -1))
          c = False
          if len(F) == 2:
            c = True
            if (1, 0) in F and (-1, 0) in F:
              r[i][j] = '|'
            if (0, 1) in F and (0, -1) in F:
              r[i][j] = '-'
            if (-1, 0) in F and (0, 1) in F:
              r[i][j] = 'L'
            if (1, 0) in F and (0, 1) in F:
              r[i][j] = 'F'
            if (1, 0) in F and (0, -1) in F:
              r[i][j] = '7'
            if (-1, 0) in F and (0, -1) in F:
              r[i][j] = 'J'
          if len(I) == 2:
            c = True
            if (1, 0) in I and (-1, 0) in I:
              r[i][j] = '-'
            if (0, 1) in I and (0, -1) in I:
              r[i][j] = '|'
            if (-1, 0) in I and (0, 1) in I:
              r[i][j] = '7'
            if (1, 0) in I and (0, 1) in I:
              r[i][j] = 'J'
            if (1, 0) in I and (0, -1) in I:
              r[i][j] = 'L'
            if (-1, 0) in I and (0, -1) in I:
              r[i][j] = 'F'
          if c:
            updates += 1
    if updates == 0:
      break

  with open('output-1.txt', 'w') as f:
    for l in r:
      f.write(''.join(l) + '\n')

  A = 0
  V = {
    '.': 0,
    '#': 0,
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
  }

  for i in range(len(r)):
    for j in range(len(r)):
      A += V[r[i][j]] * (1 + i + j * 1000)

  print(A)


def part2():
  r = list(map(list, reader()))

  while True:
    updates = 0
    for i in range(len(r)):
      for j in range(len(r[i])):
        if r[i][j] == '.':
          F = set()
          I = set()
          if i + 1 in range(len(r)) and r[i + 1][j] in {'|', 'L', 'J'}:
            F.add((1, 0))
          elif i + 1 not in range(len(r)) or r[i + 1][j] in {'#', '-', 'F', '7'}:
            I.add((1, 0))
          if i - 1 in range(len(r)) and r[i - 1][j] in {'|', 'F', '7'}:
            F.add((-1, 0))
          elif i - 1 not in range(len(r)) or r[i - 1][j] in {'#', '-', 'J', 'L'}:
            I.add((-1, 0))
          if j + 1 in range(len(r[i])) and r[i][j + 1] in {'-', 'J', '7'}:
            F.add((0, 1))
          elif j + 1 not in range(len(r[i])) or r[i][j + 1] in {'#', '|', 'F', 'L'}:
            I.add((0, 1))
          if j - 1 in range(len(r[i])) and r[i][j - 1] in {'-', 'F', 'L'}:
            F.add((0, -1))
          elif j - 1 not in range(len(r[i])) or r[i][j - 1] in {'#', '|', 'J', '7'}:
            I.add((0, -1))
          c = False
          if len(F) == 2:
            c = True
            if (1, 0) in F and (-1, 0) in F:
              r[i][j] = '|'
            if (0, 1) in F and (0, -1) in F:
              r[i][j] = '-'
            if (-1, 0) in F and (0, 1) in F:
              r[i][j] = 'L'
            if (1, 0) in F and (0, 1) in F:
              r[i][j] = 'F'
            if (1, 0) in F and (0, -1) in F:
              r[i][j] = '7'
            if (-1, 0) in F and (0, -1) in F:
              r[i][j] = 'J'
          if len(I) == 2:
            c = True
            if (1, 0) in I and (-1, 0) in I:
              r[i][j] = '-'
            if (0, 1) in I and (0, -1) in I:
              r[i][j] = '|'
            if (-1, 0) in I and (0, 1) in I:
              r[i][j] = '7'
            if (1, 0) in I and (0, 1) in I:
              r[i][j] = 'J'
            if (1, 0) in I and (0, -1) in I:
              r[i][j] = 'L'
            if (-1, 0) in I and (0, -1) in I:
              r[i][j] = 'F'
          if c:
            updates += 1
    if updates == 0:
      break

  prob = LpProblem("problem", LpMinimize)
  V = {}
  for i in range(len(r)):
    for j in range(len(r[i])):
      if r[i][j] == '.':
        U = LpVariable(f'{i},{j}U', cat=LpBinary)
        D = LpVariable(f'{i},{j}D', cat=LpBinary)
        L = LpVariable(f'{i},{j}L', cat=LpBinary)
        R = LpVariable(f'{i},{j}R', cat=LpBinary)
        prob += U + D + L + R == 2
        V[(i, j)] = (U, D, L, R)

  for i in range(len(r)):
    for j in range(len(r[i])):
      if r[i][j] == '.':
        F = set()
        I = set()
        if i + 1 in range(len(r)) and r[i + 1][j] in {'|', 'L', 'J'}:
          F.add((1, 0))
        elif i + 1 not in range(len(r)) or r[i + 1][j] in {'#', '-', 'F', '7'}:
          I.add((1, 0))
        if i - 1 in range(len(r)) and r[i - 1][j] in {'|', 'F', '7'}:
          F.add((-1, 0))
        elif i - 1 not in range(len(r)) or r[i - 1][j] in {'#', '-', 'J', 'L'}:
          I.add((-1, 0))
        if j + 1 in range(len(r[i])) and r[i][j + 1] in {'-', 'J', '7'}:
          F.add((0, 1))
        elif j + 1 not in range(len(r[i])) or r[i][j + 1] in {'#', '|', 'F', 'L'}:
          I.add((0, 1))
        if j - 1 in range(len(r[i])) and r[i][j - 1] in {'-', 'F', 'L'}:
          F.add((0, -1))
        elif j - 1 not in range(len(r[i])) or r[i][j - 1] in {'#', '|', 'J', '7'}:
          I.add((0, -1))
        if (-1, 0) in F:
          prob += V[(i, j)][0] == 1
        if (1, 0) in F:
          prob += V[(i, j)][1] == 1
        if (0, -1) in F:
          prob += V[(i, j)][2] == 1
        if (0, 1) in F:
          prob += V[(i, j)][3] == 1
        if (-1, 0) in I:
          prob += V[(i, j)][0] == 0
        if (1, 0) in I:
          prob += V[(i, j)][1] == 0
        if (0, -1) in I:
          prob += V[(i, j)][2] == 0
        if (0, 1) in I:
          prob += V[(i, j)][3] == 0
        if i - 1 in range(len(r)) and r[i - 1][j] == '.':
          prob += V[(i, j)][0] == V[(i - 1, j)][1]
        if i + 1 in range(len(r)) and r[i + 1][j] == '.':
          prob += V[(i, j)][1] == V[(i + 1, j)][0]
        if j - 1 in range(len(r)) and r[i][j - 1] == '.':
          prob += V[(i, j)][2] == V[(i, j - 1)][3]
        if j + 1 in range(len(r)) and r[i][j + 1] == '.':
          prob += V[(i, j)][3] == V[(i, j + 1)][2]

  prob.solve(PULP_CBC_CMD(msg=0))

  bb = list(map(lambda l: list(filter(lambda c: c in {'.', '#', 'L', '7', 'F', 'J', '|', '-'}, l)),
            open(f"output.txt", 'r').read().splitlines()))

  for i in range(len(bb)):
    for j in range(len(bb[i])):
      if '[' in bb[i][j]:
        print(bb[i][j])
        bb[i][j] = bb[i][j][5]

  B = [[r[i][j] for j in range(len(r[i]))] for i in range(len(r))]
  for i in range(len(r)):
    for j in range(len(r[i])):
      if (i, j) in V:
        U = value(V[(i, j)][0])
        D = value(V[(i, j)][1])
        L = value(V[(i, j)][2])
        R = value(V[(i, j)][3])
        if U == 1 and D == 1:
          B[i][j] = '|'
        elif U == 1 and L == 1:
          B[i][j] = 'J'
        elif U == 1 and R == 1:
          B[i][j] = 'L'
        elif D == 1 and L == 1:
          B[i][j] = '7'
        elif D == 1 and R == 1:
          B[i][j] = 'F'
        elif L == 1 and R == 1:
          B[i][j] = '-'

  D = {
    '|': {(1, 0), (-1, 0)},
    '-': {(0, 1), (0, -1)},
    'F': {(1, 0), (0, 1)},
    '7': {(1, 0), (0, -1)},
    'L': {(-1, 0), (0, 1)},
    'J': {(-1, 0), (0, -1)}
  }

  L = [[0 for j in range(len(r[i]))] for i in range(len(r))]
  P = [[(i, j) for j in range(len(r[i]))] for i in range(len(r))]

  def find(x):
    if P[x[0]][x[1]] == x:
      return x
    P[x[0]][x[1]] = find(P[x[0]][x[1]])
    return P[x[0]][x[1]]

  def union(x, y):
    px = find(x)
    py = find(y)
    if px != py:
      P[py[0]][py[1]] = px

  l = 1
  for i in range(len(r)):
    for j in range(len(r[i])):
      if L[i][j] == 0 and B[i][j] != '#':
        S = deque([(i, j)])
        L[i][j] = l
        while S:
          ii, jj = S.pop()
          for di, dj in D[B[ii][jj]]:
            if L[ii + di][jj + dj] == 0:
              L[ii + di][jj + dj] = l
              union((i, j), (ii + di, jj + dj))
              S.append((ii + di, jj + dj))
        l += 1

  def gen_all(s):
    if len(s) == 4:
      yield s
    else:
      for k in D:
        if len(s) == 1 and ((0, -1) in D[k]) != ((0, 1) in D[s[0]]):
          continue
        elif len(s) == 2 and ((-1, 0) in D[k]) != ((1, 0) in D[s[0]]):
          continue
        elif len(s) == 3 and (((-1, 0) in D[k]) != ((1, 0) in D[s[1]]) or ((0, -1) in D[k]) != ((0, 1) in D[s[2]])):
          continue
        yield from gen_all(s + k)

  G = defaultdict(list)
  for s in gen_all(""):
    g = ((-1, 0) in D[s[0]], (-1, 0) in D[s[1]], (0, 1) in D[s[1]], (0, 1) in D[s[3]],
         (1, 0) in D[s[3]], (1, 0) in D[s[2]], (0, -1) in D[s[2]], (0, -1) in D[s[0]])
    G[g].append(s)
    # print(s, g)

  M = {}
  for k in G:
    if len(G[k]) == 2:
      M[G[k][0]] = G[k][1]
      M[G[k][1]] = G[k][0]
  # print(n)

  # M = {
  #   "---7": "7FJ|",
  #   "LJF7": "||||",
  #   "||JL": "LJ--",
  #   "----": "7FJL",
  #   "-JF-": "7||L",
  #   "L--7": "|FJ|"
  # }

  for _ in range(3):
    for i in range(len(r) - 1):
      for j in range(len(r[i]) - 1):
        ls = {find((i, j)), find((i + 1, j)),
              find((i, j + 1)), find((i + 1, j + 1))}
        ss = {r[i][j], r[i + 1][j], r[i][j + 1], r[i + 1][j + 1]}
        if len(ls) > 1 and ss == {'.'}:
          k = f'{B[i][j]}{B[i][j + 1]}{B[i + 1][j]}{B[i + 1][j + 1]}'
          if k in M:
            nk = M[k]
            B[i][j] = nk[0]
            B[i][j + 1] = nk[1]
            B[i + 1][j] = nk[2]
            B[i + 1][j + 1] = nk[3]
            g = list(ls)
            for ii in range(1, len(g)):
              union(g[ii - 1], g[ii])

  # S = 0

  # for i in range(len(r) - 1):
  #   for j in range(len(r[i]) - 1):
  #     ls = {find((i, j)), find((i + 1, j)),
  #           find((i, j + 1)), find((i + 1, j + 1))}
  #     ss = {r[i][j], r[i + 1][j], r[i][j + 1], r[i + 1][j + 1]}
  #     if len(ls) > 1 and ss == {'.'}:
  #       print(i, j)
  #       print(ls, len(ls))
  #       print(f'{B[i][j]}{B[i][j + 1]}')
  #       print(f'{B[i + 1][j]}{B[i + 1][j + 1]}')
  #       print()
  #       S += 1

  # with open('output.txt', 'w') as f:
  #   for l in B:
  #     f.write(''.join(l) + '\n')

  L = [[0 for j in range(len(r[i]))] for i in range(len(r))]
  P = [[(i, j) for j in range(len(r[i]))] for i in range(len(r))]

  B = [[bb[i][j] for j in range(len(bb[i]))] for i in range(len(bb))]

  l = 1
  for i in range(len(r)):
    for j in range(len(r[i])):
      if L[i][j] == 0 and B[i][j] != '#':
        S = deque([(i, j)])
        L[i][j] = l
        while S:
          ii, jj = S.pop()
          for di, dj in D[B[ii][jj]]:
            if L[ii + di][jj + dj] == 0:
              L[ii + di][jj + dj] = l
              union((i, j), (ii + di, jj + dj))
              S.append((ii + di, jj + dj))
        l += 1

  C = defaultdict(int)
  for l in L:
    for i in l:
      if i > 0:
        C[i] += 1

  print(C)

  # for i in range(len(B)):
  #   for j in range(len(B[i])):
  #     if L[i][j] == 0:
  #       B[i][j] = f'\033[30m{B[i][j]}\033[0m'
  #     elif r[i][j] != '.' and L[i][j] != 1:
  #       B[i][j] = f'\033[31m{B[i][j]}\033[0m'
  #     elif r[i][j] != '.':
  #       B[i][j] = f'\033[32m{B[i][j]}\033[0m'
  #     elif L[i][j] != 1:
  #       B[i][j] = f'\033[33m{B[i][j]}\033[0m'

  for l in B:
    print(''.join(l))
  # with open('output.txt', 'w') as f:
  #   for l in B:
  #     f.write(''.join(l) + '\n')

  A = 0
  V = {
    '.': 0,
    '#': 0,
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
  }

  for i in range(len(r)):
    for j in range(len(r)):
      A += V[B[i][j]] * (1 + i + j * 1000)
  print(A)

  # 8845845126 too high
  # 8801281494
  # 8755402053 too high

  # T = len(r) * len(r[0])
  # for i in range(len(r)):
  #   for j in range(len(r)):
  #     if r[i][j] == '#':
  #       T -= 1

  # D = {
  #   '|': {(1, 0), (-1, 0)},
  #   '-': {(0, 1), (0, -1)},
  #   'F': {(1, 0), (0, 1)},
  #   '7': {(1, 0), (0, -1)},
  #   'L': {(-1, 0), (0, 1)},
  #   'J': {(-1, 0), (0, -1)}
  # }

  # R = {
  #   (1, 0): {'|', 'F', '7'},
  #   (-1, 0): {'|', 'L', 'J'},
  #   (0, 1): {'-', 'F', 'L'},
  #   (0, -1): {'-', 'J', '7'}
  # }

  # V = set()

  # def solve(p, d):
  #   if p in V:
  #     return True
  #   V.add(p)
  #   i, j = p
  #   di, dj = d
  #   if r[i][j] in D:
  #     ndi, ndj = list(D[r[i][j]] - {(-di, -dj)})[0]
  #     if solve((i + ndi, j + ndj), (ndi, ndj)):
  #       return True
  #   else:
  #     F = set()
  #     I = set()
  #     if i + 1 in range(len(r)) and r[i + 1][j] in {'|', 'L', 'J'}:
  #       F.add((1, 0))
  #     elif i + 1 not in range(len(r)) or r[i + 1][j] in {'#', '-', 'F', '7'}:
  #       I.add((1, 0))
  #     if i - 1 in range(len(r)) and r[i - 1][j] in {'|', 'F', '7'}:
  #       F.add((-1, 0))
  #     elif i - 1 not in range(len(r)) or r[i - 1][j] in {'#', '-', 'J', 'L'}:
  #       I.add((-1, 0))
  #     if j + 1 in range(len(r[i])) and r[i][j + 1] in {'-', 'J', '7'}:
  #       F.add((0, 1))
  #     elif j + 1 not in range(len(r[i])) or r[i][j + 1] in {'#', '|', 'F', 'L'}:
  #       I.add((0, 1))
  #     if j - 1 in range(len(r[i])) and r[i][j - 1] in {'-', 'F', 'L'}:
  #       F.add((0, -1))
  #     elif j - 1 not in range(len(r[i])) or r[i][j - 1] in {'#', '|', 'J', '7'}:
  #       I.add((0, -1))
  #     c = False
  #     if len(F) == 2:
  #       c = True
  #       if (1, 0) in F and (-1, 0) in F:
  #         r[i][j] = '|'
  #       if (0, 1) in F and (0, -1) in F:
  #         r[i][j] = '-'
  #       if (-1, 0) in F and (0, 1) in F:
  #         r[i][j] = 'L'
  #       if (1, 0) in F and (0, 1) in F:
  #         r[i][j] = 'F'
  #       if (1, 0) in F and (0, -1) in F:
  #         r[i][j] = '7'
  #       if (-1, 0) in F and (0, -1) in F:
  #         r[i][j] = 'J'
  #     if len(I) == 2:
  #       c = True
  #       if (1, 0) in I and (-1, 0) in I:
  #         r[i][j] = '-'
  #       if (0, 1) in I and (0, -1) in I:
  #         r[i][j] = '|'
  #       if (-1, 0) in I and (0, 1) in I:
  #         r[i][j] = '7'
  #       if (1, 0) in I and (0, 1) in I:
  #         r[i][j] = 'J'
  #       if (1, 0) in I and (0, -1) in I:
  #         r[i][j] = 'L'
  #       if (-1, 0) in I and (0, -1) in I:
  #         r[i][j] = 'F'
  #     if c:
  #       ndi, ndj = list(D[r[i][j]] - {(-di, -dj)})[0]
  #       if solve((i + ndi, j + ndj), (ndi, ndj)):
  #         return True
  #     else:
  #       S = set()
  #       for d in F:
  #         S |= R[d]
  #       for d in I:
  #         S -= R[d]
  #       for s in S:
  #         r[i][j] = s
  #         ndi, ndj = list(D[r[i][j]] - {(-di, -dj)})[0]
  #         if solve((i + ndi, j + ndj), (ndi, ndj)):
  #           return True
  #     r[i][j] = '.'
  #   V.remove(p)
  #   return False

  # solve((0, 0), (-1, 0))

  # A = 0
  # V = {
  #   '.': 0,
  #   '#': 0,
  #   '|': 2,
  #   '-': 3,
  #   'F': 5,
  #   '7': 7,
  #   'L': 11,
  #   'J': 13
  # }

  # for i in range(len(r)):
  #   for j in range(len(r)):
  #     A += V[r[i][j]] * (1 + i + j * 1000)
  # print(A)


part1()
part2()
