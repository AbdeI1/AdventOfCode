from functools import cache
from heapq import heappop, heappush, heapify
from collections import deque
import os
os.chdir(os.path.dirname(__file__))


def reader():
  return open(f"input.txt", 'r').read().splitlines()


def part1():
  R = {s[0][6]: (s[1].splitlines(), s[2].splitlines()) for s in map(lambda s: s.split(
    '\n\n'), '\n'.join(reader()).split('\n\n\n'))}

  S = {'\n'.join(R[r][1]) for r in R}

  @cache
  def solve(r, s, l=0):
    M = R[r][1] if l == 0 else R[r][0]
    m, n = len(M), len(M[0])
    E = {'L': (m // 2, 0, 'L'), 'T': (0, n // 2, 'T'),
         'R': (m // 2, n - 1, 'R'), 'B': (m - 1, n // 2, 'B')}
    sp = {E[s]}
    ep = set(E.values()) - sp
    Q = [(0, 0, p) for p in sp]
    V = {}
    ret = {}
    while Q:
      _, d, (pi, pj, ss) = heappop(Q)
      if (pi, pj, ss) in V:
        continue
      else:
        V[(pi, pj, ss)] = d
      if (pi, pj, ss) in ep:
        ret[ss] = d
      if len(ret) == len(ep):
        return ret
      if l > 0:
        for nc, rd in solve(M[pi][pj], ss, l - 1).items():
          if (pi, pj, nc) not in V:
            heappush(Q, (d + rd, d + rd, (pi, pj, nc)))
        di, dj, c = {'L': (0, -1, 'R'), 'T': (-1, 0, 'B'),
                     'R': (0, 1, 'L'), 'B': (1, 0, 'T')}[ss]
        npi, npj = pi + di, pj + dj
        if npi in range(m) and npj in range(n) and M[npi][npj] != '#' and (npi, npj, c) not in V:
          heappush(Q, (d + 1, d + 1, (npi, npj, c)))
      else:
        for di, dj, c in {(0, -1, 'L'), (-1, 0, 'T'), (0, 1, 'R'), (1, 0, 'B')}:
          npi, npj = pi + di, pj + dj
          if npi in range(m) and npj in range(n) and M[npi][npj] != '#' and (npi, npj, c) not in V:
            heappush(Q, (d + 1, d + 1, (npi, npj, c)))
    return ret

  print(solve("T", 'L', 9)['R'])


def part2():
  pass


part1()
part2()


# def solve(r, l, s):
#     print(r, l, s)
#     if l == 0:
#       E = {(len(R[r][1]) // 2, 0), (0, len(R[r][1][0]) // 2), (len(R[r][1]) //
#                                                                2, len(R[r][1][0]) - 1), (len(R[r][1]) - 1, len(R[r][1][0]) // 2)}
#       sp = set()
#       match s:
#         case 0:
#           sp = {(len(R[r][1]) // 2, 0)}
#         case 1:
#           sp = {(0, len(R[r][1][0]) // 2)}
#         case 2:
#           sp = {(len(R[r][1]) // 2, len(R[r][1][0]) - 1)}
#         case 3:
#           sp = {(len(R[r][1]) - 1, len(R[r][1][0]) // 2)}
#       ep = E - sp
#       Q = [(0, 0, p) for p in sp]
#       V = {p: 0 for p in sp}
#       ret = {}
#       while Q:
#         _, d, (pi, pj) = heappop(Q)
#         for di, dj, c in {(1, 0, 3), (-1, 0, 1), (0, 1, 2), (0, -1, 0)}:
#           npi, npj = pi + di, pj + dj
#           if npi in range(len(R[r][1])) and npj in range(len(R[r][1][npi])) and R[r][1][npi][npj] != '#' and (npi, npj) not in V:
#             V[(npi, npj)] = d + 1
#             if (npi, npj) in ep:
#               ret[(npi, npj, c)] = d + 1
#             if len(ret) == len(ep):
#               return ret
#             heappush(Q, (d + 1, d + 1, (npi, npj)))
#       return ret
#     else:
#       E = {(i, 0, 0) for i in range(len(R[r][0]))} | {(0, j, 1) for j in range(len(R[r][0][0]))} | {(i, len(
#         R[r][0][i]) - 1, 2) for i in range(len(R[r][0]))} | {(len(R[r][0]) - 1, j, 3) for j in range(len(R[r][0][0]))}
#       sp = set()
#       match s:
#         case 0:
#           sp = {(i, 0, s) for i in range(len(R[r][0]))}
#         case 1:
#           sp = {(0, j, s) for j in range(len(R[r][0][0]))}
#         case 2:
#           sp = {(i, len(R[r][0][i]) - 1, s) for i in range(len(R[r][0]))}
#         case 3:
#           sp = {(len(R[r][0]) - 1, j, s) for j in range(len(R[r][0][0]))}
#       ep = E - sp
#       print(sp, ep)
#       Q = [(0, 0, l, i, j, s) for i, j, s in sp]
#       heapify(Q)
#       V = {p: 0 for p in sp}
#       ret = {}
#       while Q:
#         _, d, lev, pi, pj, c = heappop(Q)
#         rs = solve(R[r][0][pi][pj], l - 1, c)
#         for (epi, epj, rc), rd in rs.items():
#           di, dj = {0: (0, -1), 1: (-1, 0), 2: (0, 1), 3: (1, 0)}[rc]
#           npi, npj = pi + di, pj + dj
#           if (pi, pj, rc) in ep:
#             if (pi, pj, rc) in V:
#               V[(pi, pj, rc)] = min(V[(pi, pj, rc)], d + rd)
#             else:
#               V[(pi, pj, rc)] = d + rd
#             ret[(pi, pj, rc)] = V[(pi, pj, rc)]
#           if len(ret) == len(ep):
#             return ret
#           if npi in range(len(R[r][0])) and npj in range(len(R[r][0][npi])) and (npi, npj, (c + 2) % 2) not in V:
#             V[(npi, npj, (c + 2) % 2)] = d + rd + 1
#             heappush(Q, (d + rd + 1, d + rd + 1, lev, npi, npj, (c + 2) % 2))
#       return ret

#   print(solve("T", 1, 0))
