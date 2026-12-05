import os
from collections import deque
os.chdir(os.path.dirname(__file__))


def reader():
  return open(f"input.txt", 'r').read().splitlines()


def part1():
  r = list(map(lambda s: s[1:-1], reader()[0].split()))

  def op(s: str):
    if s == 'oct':
      return (lambda x: int(f"{x:o}"))
    elif s == 'bksp':
      return (lambda x: x // 10)
    elif '->' in s:
      return (lambda x: int(f"{x}".replace(s[0], s[-1])))
    elif s.startswith('*'):
      return (lambda x: x * int(s[-1]))
    elif s.startswith('/'):
      return (lambda x: x // int(s[-1]))
    else:
      return (lambda x: x * 10 + int(s[-1]))

  S = set()

  def f(s, n):
    S.add(s)
    if n <= 0:
      return
    for b in r:
      f(op(b)(s), n - 1)

  f(0, 3)
  print(sum(S))


def part2():
  r = list(map(lambda s: s[1:-1], reader()[0].split()))

  def op(s: str):
    if s == 'oct':
      return (lambda x: int(f"{x:o}"))
    elif s == 'bksp':
      return (lambda x: x // 10)
    elif '->' in s:
      return (lambda x: int(f"{x}".replace(s[0], s[-1])))
    elif s.startswith('*'):
      return (lambda x: x * int(s[-1]))
    elif s.startswith('/'):
      return (lambda x: x // int(s[-1]))
    else:
      return (lambda x: x * 10 + int(s[-1]))

  S = set()
  Q = deque([0])

  while Q:
    x = Q.pop()
    S.add(x)
    for b in r:
      y = op(b)(x)
      if y not in S and y < 10 ** 4:
        Q.append(y)

  print(sum(S))


part1()
part2()
