import os
os.chdir(os.path.dirname(__file__))


def reader():
  return open(f"input.txt", 'r').read().splitlines()


def part1():
  r = reader()
  A = 0
  for c in r:
    for i in range(1, len(c) + 1):
      pre = list(c[:i])
      s = 0
      for j in range(i, len(c)):
        if pre[s] != '?' and c[j] != '?' and pre[s] != c[j]:
          break
        if pre[s] == '?':
          pre[s] = c[j]
        s += 1
        s %= len(pre)
      else:
        A += i
        break
  print(A)


def part2():
  r = reader()
  A = 0
  c = ''.join(r)
  for i in range(1, len(c) + 1):
    pre = list(c[:i])
    s = 0
    for j in range(i, len(c)):
      if pre[s] != '?' and c[j] != '?' and pre[s] != c[j]:
        break
      if pre[s] == '?':
        pre[s] = c[j]
      s += 1
      s %= len(pre)
    else:
      A += i
      break
  print(A)


part1()
part2()
