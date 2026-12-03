from itertools import product
import os
os.chdir(os.path.dirname(__file__))


def reader():
  return open(f"input.txt", 'r').read().splitlines()


def part1():
  r = reader()
  m, n = len(r), len(r[0])
  A = 0
  for i, j in product(range(m), range(n)):
    if r[i][j] == '#':
      for s in range(1, min(m - i, n - j)):
        if r[i + s][j + s] == '#' and r[i][j + s] == '#' and r[i + s][j] == '#':
          A += 1
  print(A)


def part2():
  r = reader()
  m, n = len(r), len(r[0])
  A = 0
  for i, j in product(range(m), range(n)):
    if r[i][j] == '#':
      for k, l in product(range(i, m), range(j + 1, n)):
        if r[k][l] == '#':
          p = k, l
          d = k - i, l - j
          for _ in range(2):
            d = d[1], -d[0]
            p = p[0] + d[0], p[1] + d[1]
            if p[0] not in range(m) or p[1] not in range(n) or r[p[0]][p[1]] != '#':
              break
          else:
            A += 1
  print(A)


part1()
part2()
