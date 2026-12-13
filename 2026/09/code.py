from collections import deque
from pulp import LpVariable, LpProblem, LpInteger, LpMinimize, PULP_CBC_CMD, value, LpBinary, lpSum
import sys
import os
from collections import defaultdict
os.chdir(os.path.dirname(__file__))
sys.setrecursionlimit(5000)


def reader():
  return open(f"input.txt", 'r').read().splitlines()


P = {
  '|': {(1, 0), (-1, 0)},
  '-': {(0, 1), (0, -1)},
  'L': {(-1, 0), (0, 1)},
  'J': {(-1, 0), (0, -1)},
  'F': {(1, 0), (0, 1)},
  '7': {(1, 0), (0, -1)}
}

R = defaultdict(set)
for k, v in P.items():
  for d in v:
    R[d].add(k)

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


def part1():
  r = list(map(list, reader()))
  m, n = len(r), len(r[0])

  S = deque([])
  for i in range(m):
    for j in range(n):
      if r[i][j] == '#' or r[i][j] in P:
        S.append((i, j))

  while S:
    pi, pj = S.pop()
    for i, j in [(pi + di, pj + dj) for di, dj in R if pi + di in range(m) and pj + dj in range(n)]:
      if r[i][j] == '.':
        p = set(P.keys())
        for di, dj in R:
          if i + di in range(m) and j + dj in range(n) and r[i + di][j + dj] in R[(-di, -dj)]:
            p &= R[(di, dj)]
          elif i + di not in range(m) or j + dj not in range(n) or r[i + di][j + dj] == '#' or (r[i + di][j + dj] != '.' and r[i + di][j + dj] not in R[(-di, -dj)]):
            p -= R[(di, dj)]
        if len(p) == 1:
          r[i][j] = list(p)[0]
          S.append((i, j))

  print(sum(V[r[i][j]] * (1 + i + j * 1000)
        for i in range(m) for j in range(n)))


def part2():
  r = list(map(list, reader()))


part1()
part2()
