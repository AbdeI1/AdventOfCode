import os
os.chdir(os.path.dirname(__file__))


def reader():
  return open(f"input.txt", 'r').read().splitlines()


D = {
  'N': (-1, 0),
  'E': (0, 1),
  'S': (1, 0),
  'W': (0, -1)
}


def part1():
  r = [(l[0], int(l[1:])) for l in reader()]
  p = (0, 0)
  d = 1
  DI = [(-1, 0), (0, 1), (1, 0), (0, -1)]
  for a, v in r:
    if a in D:
      p = p[0] + D[a][0] * v, p[1] + D[a][1] * v
    elif a in {'R', 'L'}:
      d = (d + ((v if a == 'R' else -v) % 360) // 90) % 4
    elif a == 'F':
      p = p[0] + DI[d][0] * v, p[1] + DI[d][1] * v
  print(sum(map(abs, p)))


def part2():
  r = [(l[0], int(l[1:])) for l in reader()]
  p = (0, 0)
  w = (-1, 10)
  COS = [1, 0, -1, 0]
  SIN = [0, 1, 0, -1]
  for a, v in r:
    if a in D:
      w = w[0] + D[a][0] * v, w[1] + D[a][1] * v
    elif a in {'R', 'L'}:
      v = ((v if a == 'R' else -v) % 360) // 90
      w = w[0] * COS[v] + w[1] * SIN[v], w[0] * -SIN[v] + w[1] * COS[v]
    elif a == 'F':
      p = p[0] + w[0] * v, p[1] + w[1] * v
  print(sum(map(abs, p)))


part1()
part2()
