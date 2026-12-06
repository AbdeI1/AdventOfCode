import numpy as np
from collections import deque, defaultdict
import os
os.chdir(os.path.dirname(__file__))


def reader():
  return open(f"input.txt", 'r').read().splitlines()


def part1():
  r = eval(f"{{{'},'.join(reader()).replace('-', ':{')}}}}}")
  G = defaultdict(set)

  for n in r:
    for nn in r[n]:
      G[n].add(nn)
      G[nn].add(n)

  C = []
  for n in G:
    if len(G[n]) == 2:
      C.append(n)

  def bfs(s, e):
    Q = deque([s])
    P = {s: -1}

    while Q:
      n = Q.popleft()
      if n == e:
        break
      for nn in G[n]:
        if nn not in P:
          P[nn] = n
          Q.append(nn)

    p = deque([e])
    n = e
    while n != s:
      p.appendleft(P[n])
      n = P[n]

    return list(p)

  Sl = []
  for c2 in C[1:]:
    p = bfs(C[0], c2)
    Sl.append((len(p), c2, p))

  Sl.sort()

  M = [[0 for _ in range(Sl[0][0])] for _ in range(Sl[1][0])]
  for n in range(Sl[0][0]):
    M[0][n] = Sl[0][2][n]
  for m in range(Sl[1][0]):
    M[m][0] = Sl[1][2][m]

  for m in range(1, len(M)):
    for n in range(1, len(M[m])):
      nn = (G[M[m - 1][n]] & G[M[m][n - 1]]) - {M[m - 1][n - 1]}
      M[m][n] = list(nn)[0]

  print(M[len(M) // 2][len(M[0]) // 2])


def part2():
  r = eval(f"{{{'},'.join(reader()).replace('-', ':{')}}}}}")
  G = defaultdict(set)

  for n in r:
    for nn in r[n]:
      G[n].add(nn)
      G[nn].add(n)

  C = []
  for n in G:
    if len(G[n]) == 2:
      C.append(n)

  def bfs(s, e):
    Q = deque([s])
    P = {s: -1}

    while Q:
      n = Q.popleft()
      if n == e:
        break
      for nn in G[n]:
        if nn not in P:
          P[nn] = n
          Q.append(nn)

    p = deque([e])
    n = e
    while n != s:
      p.appendleft(P[n])
      n = P[n]

    return list(p)

  Sl = []
  for c2 in C[1:]:
    p = bfs(C[0], c2)
    Sl.append((len(p), c2, p))

  Sl.sort()
  CC = {}

  M = [[0 for _ in range(Sl[0][0])] for _ in range(Sl[1][0])]
  for n in range(Sl[0][0]):
    M[0][n] = Sl[0][2][n]
    CC[M[0][n]] = (0, n)
  for m in range(Sl[1][0]):
    M[m][0] = Sl[1][2][m]
    CC[M[m][0]] = (m, 0)

  for m in range(1, len(M)):
    for n in range(1, len(M[m])):
      nn = (G[M[m - 1][n]] & G[M[m][n - 1]]) - {M[m - 1][n - 1]}
      M[m][n] = list(nn)[0]
      CC[M[m][n]] = (m, n)

  rc1 = (47, 30)
  rc2 = (29, 59)
  rc3 = (56, 35)

  oc = np.matrix(
    list(map(lambda p: (p[0], p[1], 1), [CC[1], CC[2], CC[3]]))).T
  rc = np.matrix(
    list(map(lambda p: (p[0], p[1], 1), [rc1, rc2, rc3]))).T

  T = np.round(rc @ np.linalg.inv(oc)).astype(int)
  p = T @ np.matrix([CC[2026][0], CC[2026][1], 1]).T

  print(f"{p.item(0)},{p.item(1)}")


part1()
part2()
