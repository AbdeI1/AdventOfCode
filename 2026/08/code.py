from math import sqrt, ceil
import os
os.chdir(os.path.dirname(__file__))


def reader():
  return open(f"input.txt", 'r').read().splitlines()


def part1():
  r = reader()
  seed = r[0].split(': ')[1]
  start = int(r[1].split(': ')[1])
  length = int(r[2].split(': ')[1])

  password = seed
  n = 1
  while len(password) < start + length:
    password += password[(n - 1):(2 * n - 1)][::-1]
    n += 1

  print(password[start - 1:start + length - 1])


def part2():
  r = reader()
  seed = r[0].split(': ')[1]
  start = int(r[1].split(': ')[1])
  length = int(r[2].split(': ')[1])
  C = 100000000000000

  start += C

  def get_val(i):
    while i >= len(seed):
      n = ceil((-1 + sqrt(1 + 8 * (i - len(seed) + 1))) / 2) - 1
      bf = (n * (n + 1) // 2) + len(seed)
      i = 2 * n - (i - bf)
    return seed[i]

  print(''.join(map(get_val, range(start - 1, start + length - 1))))


part1()
part2()
