from itertools import product
import os
os.chdir(os.path.dirname(__file__))


def reader():
  return open(f"input.txt", 'r').read().splitlines()


def part1():
  r = reader()
  m, n = len(r), len(r[0])
  A = 0
  T = {(i, j) for i, j in product(range(m), range(n)) if r[i][j] == '#'}
  for i, j in T:
    for s in range(1, min(m - i, n - j)):
      if T.issuperset({(i, j + s), (i + s, j), (i + s, j + s)}):
        A += 1
  print(A)


def part2():
  r = reader()
  m, n = len(r), len(r[0])
  A = 0
  T = {(i, j) for i, j in product(range(m), range(n)) if r[i][j] == '#'}
  for t1 in T:
    for t2 in T:
      if t2[0] < t1[0] or t2[1] <= t1[1]:
        continue
      d = t2[0] - t1[0], t2[1] - t1[1]
      if T.issuperset({(t1[0] + d[1], t1[1] - d[0]), (t2[0] + d[1], t2[1] - d[0])}):
        A += 1
  print(A)


part1()
part2()
