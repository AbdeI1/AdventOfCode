from heapq import heappop, heappush
from collections import deque
import os
os.chdir(os.path.dirname(__file__))


def reader():
  return open(f"input.txt", 'r').read().splitlines()


def part1():
  R = list(map(lambda s: list(map(list, s.splitlines())),
           '\n'.join(reader()).split("\n\n")))

  D = {(1, 0), (-1, 0), (0, 1), (0, -1)}

  A = 1
  for r in R:
    T = 0
    for i in range(len(r)):
      for j in range(len(r[i])):
        if r[i][j] == '@':
          Q = deque([(i, j, 0)])
          V = {(i, j)}
          while Q:
            ii, jj, d = Q.popleft()
            for di, dj in D:
              if ii + di in range(len(r)) and jj + dj in range(len(r[ii + di])) and (ii + di, jj + dj) not in V and r[ii + di][jj + dj] != '#':
                V.add((ii + di, jj + dj))
                if r[ii + di][jj + dj] == 'S':
                  T += (d + 1)
                  Q = []
                  break
                Q.append((ii + di, jj + dj, d + 1))
    A *= T
  print(A)


def part2():
  R = list(map(lambda s: list(map(list, s.splitlines())),
               '\n'.join(reader()).split("\n\n")))

  D = {(1, 0), (-1, 0), (0, 1), (0, -1)}

  A = 1
  for r in R:
    T = 0
    sp = set()
    ep = set()
    for i in range(len(r)):
      for j in range(len(r[i])):
        if r[i][j] == '@':
          sp.add((i, j))
        elif r[i][j] == 'S':
          ep.add((i, j))
    H = [[-1 for _ in range(len(r[i]))] for i in range(len(r))]
    for p in ep:
      S = deque([(p, 0)])
      H[p[0]][p[1]] = 0
      while S:
        (i, j), d = S.popleft()
        for di, dj in D:
          if r[i + di][j + dj] != '#' and H[i + di][j + dj] == -1:
            H[i + di][j + dj] = d + 1
            S.append(((i + di, j + dj), d + 1))
    P = tuple(sp)
    h = max(H[i][j] for i, j in P)
    Q = [(h, 0, P)]
    V = {P}
    while Q and T == 0:
      _, d, p = heappop(Q)
      for di, dj in D:
        np = tuple((i + di, j + dj) if r[i + di]
                   [j + dj] != '#' else (i, j) for i, j in p)
        if np not in V:
          V.add(np)
          if all(r[i][j] == 'S' for i, j in np):
            T += (d + 1)
            break
          h = max(H[i][j] for i, j in np)
          heappush(Q, (d + 1 + h, d + 1, np))
    A *= T
  print(A)


part1()
part2()
