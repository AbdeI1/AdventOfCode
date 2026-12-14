from collections import deque
import os
from collections import defaultdict
os.chdir(os.path.dirname(__file__))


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
          (r[i][j],) = p
          S.append((i, j))

  print(sum(V[r[i][j]] * (1 + i + j * 1000)
        for i in range(m) for j in range(n)))


def part2():
  r = list(map(list, reader()))
  m, n = len(r), len(r[0])

  E = [[{} for _ in range(n)] for _ in range(m)]

  def find(i, j, d):
    S = deque([(i, j, d)])
    while r[i][j] != '.':
      S.append((i, j, d))
      if d in E[i][j]:
        i, j, d = E[i][j][d]
      else:
        ((di, dj),) = P[r[i][j]] - {(-d[0], -d[1])}
        i, j, d = i + di, j + dj, (di, dj)
    while S:
      oi, oj, od = S.pop()
      E[oi][oj][od] = (i, j, d)
    return E[oi][oj][od]

  S = deque([])
  for i in range(m):
    for j in range(n):
      if r[i][j] == '.':
        S.append((i, j))

  while S:
    i, j = S.popleft()
    p = set(P.keys())
    x = set()
    for di, dj in R:
      if i + di in range(m) and j + dj in range(n) and r[i + di][j + dj] in R[(-di, -dj)]:
        p &= R[(di, dj)]
        if len(S) > 2:
          x.add(tuple(find(i + di, j + dj, (di, dj))[:-1]))
      elif i + di not in range(m) or j + dj not in range(n) or r[i + di][j + dj] == '#' or (r[i + di][j + dj] != '.' and r[i + di][j + dj] not in R[(-di, -dj)]):
        p -= R[(di, dj)]
    p.difference_update(*[R[(pi - i, pj - j)]
                          for pi, pj in x if (pi - i, pj - j) in R])
    if len(p) == 1:
      (r[i][j],) = p
    else:
      S.append((i, j))

  print(sum(V[r[i][j]] * (1 + i + j * 1000)
        for i in range(m) for j in range(n)))


part1()
part2()
