import os
os.chdir(os.path.dirname(__file__))


def reader():
  return open(f"input.txt", 'r').read().splitlines()


def part1():
  r = reader()
  acc = 412
  for l in r:
    s = l.split()
    b = True
    if len(s) > 5:
      b = (acc < int(s[-1])) if s[-2] == '<' else (acc > int(s[-1]))
    if b:
      if s[3] == '+':
        acc += int(s[4])
      elif s[3] == '-':
        acc = int(s[2]) - acc
  print(acc)


def part2():
  r = reader()
  acc = {range(2026, 2027)}
  for l in r[::-1]:
    s = l.split()
    ns = set()
    def ni(i): return i
    if s[3] == '+':
      def ni(i): return range(i.start - int(s[4]), i.stop - int(s[4]))
    elif s[3] == '-':
      def ni(i): return range(int(s[2]) - i.stop + 1, int(s[2]) - i.start + 1)

    def b(i, inv=False): return i
    if len(s) > 5:
      def b(i, inv=False):
        if not inv:
          r = range(i.start, min(i.stop, int(
              s[-1]))) if s[-2] == '<' else range(max(i.start, int(s[-1]) + 1), i.stop)
        else:
          r = range(max(i.start, int(
            s[-1])), i.stop) if s[-2] == '<' else range(i.start, min(i.stop, int(s[-1]) + 1))
        if r.start >= r.stop:
          return None
        return r
      ns |= {b(i, True) for i in acc if b(i, True) is not None}
    ns |= {b(ni(i)) for i in acc if b(ni(i)) is not None}
    acc = set()
    R = sorted(ns, key=lambda r: (r.start, r.stop))
    i, j = R[0].start, R[0].stop
    for r in R[1:]:
      if r.start <= j:
        j = max(j, r.stop)
      else:
        acc.add(range(i, j))
        i, j = r.start, r.stop
    acc.add(range(i, j))
  print(sum(i.stop - i.start for i in acc))


part1()
part2()
