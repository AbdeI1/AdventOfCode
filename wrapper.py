from aocd import get_data, submit as aocd_submit
from time import perf_counter
from collections.abc import Iterable
import subprocess
import os
os.chdir(os.path.dirname(__file__))

token = ''
with open('.session.txt') as f:
  token = f.read().strip()


def yname(y): return f"{y}"
def dname(d): return f"{d:02}"


def init(years, days):
  for y in years:
    if not os.path.exists(yname(y)):
      os.mkdir(yname(y))
    os.chdir(yname(y))
    for d in days:
      if not os.path.exists(dname(d)):
        os.mkdir(dname(d))
      os.chdir(dname(d))
      if not os.path.exists('code.py'):
        with open('code.py', 'w') as f:
          f.write("""import os
os.chdir(os.path.dirname(__file__))


def reader():
  return open(f"input.txt", 'r').read().splitlines()


def part1():
  pass


def part2():
  pass


part1()
part2()
""")
      os.chdir('..')
    os.chdir('..')


def fetch(year, day):
  with open(f"{yname(year)}/{dname(day)}/input.txt", 'w', newline='\n') as f:
    f.write(get_data(year=year, day=day, session=token) + '\n')


def submit(year, day):
  out = subprocess.run(
    ['python', f"{yname(year)}/{dname(day)}/code.py"], capture_output=True, text=True).stdout.splitlines()
  if len(out) > 0:
    aocd_submit(out[0], part="a", year=year, day=day, session=token)
  if len(out) > 1:
    aocd_submit(out[1], part="b", year=year, day=day, session=token)


def run(year, day, o=True):

  t1 = perf_counter()
  out = subprocess.run(
      ['python', f"{yname(year)}/{dname(day)}/code.py"], capture_output=True, text=True).stdout.splitlines()
  t2 = perf_counter()
  perf = t2 - t1
  if o:
    print(f"-------- {year}, day {day} -----------")
    if len(out) > 0:
      print(f"part 1: {out[0]}")
    if len(out) > 1:
      print(f"part 2: {out[1]}")
    print(f"time  : {perf:.6f}")
  return perf


def run_all(years=None, days=None, o=True):
  perf = 0
  if years is None:
    years = [int(s) for s in os.listdir() if s.isdigit()]
    years = range(min(years), max(years) + 1)
  if not isinstance(years, Iterable):
    years = [years]
  o_days = days
  for y in years:
    days = o_days
    if days is None:
      days = [int(s) for s in os.listdir(f"./{yname(y)}") if s.isdigit()]
      days = range(min(days), max(days) + 1)
    if not isinstance(days, Iterable):
      days = [days]
    for d in days:
      perf += run(y, d, o)
  if o:
    print(f"TOTAL TIME: {perf}")
  return perf


y, d = 2026, 12

run_all(2026)
