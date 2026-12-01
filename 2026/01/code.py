from collections import Counter
from math import prod
import os
os.chdir(os.path.dirname(__file__))


def reader():
  return open(f"input.txt", 'r').read().splitlines()


def part1():
  r = list(map(int, reader()))
  C = Counter(r)
  print(prod(map(lambda t: t[0], C.most_common(3))))


def part2():
  r = list(map(int, reader()))
  C = Counter(r)
  print(prod(map(lambda t: t[0], C.most_common()[-3:])))


part1()
part2()
