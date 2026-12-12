from functools import cache
from heapq import heappop, heappush
import os
os.chdir(os.path.dirname(__file__))


def reader():
  return open(f"input.txt", 'r').read().splitlines()


def part1():
  R = {s[0][6]: (s[1].splitlines(), s[2].splitlines()) for s in map(lambda s: s.split(
    '\n\n'), '\n'.join(reader()).split('\n\n\n'))}

  @cache
  def solve(r, s, l=0):
    M = R[r][1] if l == 0 else R[r][0]
    m, n = len(M), len(M[0])
    E = {'L': (m // 2, 0, 'L'), 'T': (0, n // 2, 'T'),
         'R': (m // 2, n - 1, 'R'), 'B': (m - 1, n // 2, 'B')}
    sp = {E[s]}
    ep = set(E.values()) - sp
    Q = [(0, p) for p in sp]
    V = {}
    ret = {}
    while Q:
      d, (pi, pj, ss) = heappop(Q)
      if (pi, pj, ss) in V:
        continue
      else:
        V[(pi, pj, ss)] = d
      if (pi, pj, ss) in ep:
        ret[ss] = d
      if len(ret) == len(ep):
        return ret
      if l > 0:
        for rs, rd in solve(M[pi][pj], ss, l - 1).items():
          if (pi, pj, rs) not in V:
            heappush(Q, (d + rd, (pi, pj, rs)))
        di, dj, ns = {'L': (0, -1, 'R'), 'T': (-1, 0, 'B'),
                      'R': (0, 1, 'L'), 'B': (1, 0, 'T')}[ss]
        npi, npj = pi + di, pj + dj
        if npi in range(m) and npj in range(n) and M[npi][npj] != '#' and (npi, npj, ns) not in V:
          heappush(Q, (d + 1, (npi, npj, ns)))
      else:
        for di, dj, ns in {(0, -1, 'L'), (-1, 0, 'T'), (0, 1, 'R'), (1, 0, 'B')}:
          npi, npj = pi + di, pj + dj
          if npi in range(m) and npj in range(n) and M[npi][npj] != '#' and (npi, npj, ns) not in V:
            heappush(Q, (d + 1, (npi, npj, ns)))
    return ret

  print(solve("T", 'L', 9)['R'])


def part2():
  pass


part1()
part2()
