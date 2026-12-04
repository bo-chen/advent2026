import math
import os
import re
import sys
import copy
from functools import *
from pathlib import Path

source_path = Path(__file__).resolve()
source_dir = source_path.parent

def pm(m):
    for r in m:
        s = ""
        for c in r:
            print(c, end="")
        print("")

def cpm(m):
    return [r[:] for r in m]

def stoia(pstr, delim = ","):
    return list(map(lambda x: int(x), pstr.strip().split(delim)))

def iatos(p):
    return ",".join(map(lambda x: str(x), p))

ls = []
with open(f'{source_dir}/in.txt') as fp:
    for line in fp:
        lstripped = line.strip()

        if lstripped != "":
            ls.append(lstripped)

ts = set()

for i, l in enumerate(ls):
    for j, c in enumerate(l):
        if c == "#":
            ts.add((i,j))

mi = len(ls)
mj = len(ls[0])


t = 0
for i in range(mi):
    for j in range(mj):
        for d in range(1, min(mi - i, mj - j)):
            for s in range(d):
                if (i + s, j) in ts and \
                    (i + d, j + s) in ts and \
                    (i + d - s, j + d) in ts and \
                    (i, j + d - s) in ts:
                    t += 1

print(t)
            