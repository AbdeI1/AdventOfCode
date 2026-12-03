import os
os.chdir(os.path.dirname(__file__))


def reader():
  return open(f"input.txt", 'r').read().splitlines()


def part1():
  r = reader()
  A = 0
  for i in range(len(r)):
    for j in range(len(r[i])):
      if r[i][j] == '#':
        for s in range(1, len(r)):
          if i + s in range(len(r)) and j + s in range(len(r[i])) and r[i + s][j + s] == '#' and r[i][j + s] == '#' and r[i + s][j] == '#':
            A += 1
  print(A)


def part2():
  r = reader()
  A = 0
  for i in range(len(r)):
    for j in range(len(r[i])):
      if r[i][j] == '#':
        for k in range(i, len(r)):
          for l in range(j + 1, len(r[k])):
            if r[k][l] == '#':
              dx = k - i
              dy = l - j
              if i + dx + dy in range(len(r)) and j + dy - dx in range(len(r[0])) and i + dy in range(len(r)) and j - dx in range(len(r[0])) and r[i + dx + dy][j + dy - dx] == '#' and r[i + dy][j - dx] == '#':
                A += 1
  print(A)


part1()
part2()
