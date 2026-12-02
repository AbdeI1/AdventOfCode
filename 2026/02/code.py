from functools import reduce
from itertools import pairwise
import os
os.chdir(os.path.dirname(__file__))


def reader():
  return open(f"input.txt", 'r').read().splitlines()


W = 'roygbv'
M = {c: i for (i, c) in enumerate(W)}


def part1():
  print(reduce(lambda d, c: d + (M[c] - d - 1) % len(W) + 1, reader()[0], 0))


def part2():
  r = reader()[0]
  g = list(map(lambda p: (M[p[1]] - M[p[0]] - 1) % len(W) + 1,
               pairwise(sorted(set(r), key=lambda c: -len(W) if M[c] == 0 else -M[c]))))
  print(6 * (len(r) - len(g)) + sum(g))


part1()
part2()
