from pulp import LpVariable, LpProblem, LpInteger, LpMinimize, PULP_CBC_CMD, value
import os
os.chdir(os.path.dirname(__file__))


def reader():
  return open(f"input.txt", 'r').read().splitlines()


def part1():
  r = reader()
  G = {}
  for l in r:
    w = l.split()
    if 'is at' in l:
      G[w[0]] = (0, (eval(w[3])))
    elif 'from' in l:
      G[w[0]] = (1, (w[4], eval(w[2])))
    elif 'between' in l:
      G[w[0]] = (2, (w[3], w[5]))

  C = {}

  def get_coords(w):
    if w in C:
      return C[w]
    c, v = G[w]
    match c:
      case 0:
        C[w] = v
      case 1:
        nw, (dx, dy) = v
        nx, ny = get_coords(nw)
        C[w] = (nx + dx, ny + dy)
      case 2:
        nw, mw = v
        nx, ny = get_coords(nw)
        mx, my = get_coords(mw)
        C[w] = ((nx + mx) // 2, (ny + my) // 2)
    return C[w]
  x, y = get_coords('SHOVEL')
  print(f'{x},{y}')


def part2():
  r = reader()
  V = type("realdefaultdict", (dict, ), {"__missing__": (lambda s, k: s.setdefault(k, (LpVariable(f'{k}x', cat=LpInteger),
                                                                                       LpVariable(f'{k}y', cat=LpInteger))))})()
  prob = LpProblem("problem", LpMinimize)
  for l in r:
    w = l.split()
    if w[0] not in V:
      V[w[0]] = (LpVariable(f'{w[0]}x', cat=LpInteger),
                 LpVariable(f'{w[0]}y', cat=LpInteger))
    if 'is at' in l:
      x, y = eval(w[3])
      prob += V[w[0]][0] == x
      prob += V[w[0]][1] == y
    elif 'from' in l:
      dx, dy = eval(w[2])
      prob += V[w[0]][0] == V[w[4]][0] + dx
      prob += V[w[0]][1] == V[w[4]][1] + dy
    elif 'between' in l:
      prob += V[w[0]][0] * 2 == V[w[3]][0] + V[w[5]][0]
      prob += V[w[0]][1] * 2 == V[w[3]][1] + V[w[5]][1]

  prob.solve(PULP_CBC_CMD(msg=0))
  x, y = tuple(map(lambda v: int(value(v)), V['X']))
  print(f'{x},{y}')


part1()
part2()
