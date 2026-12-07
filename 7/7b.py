import math
import os
import re
import numpy as np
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


keys = set()

for l in ls:
    k, r = l.split(" is ")
    keys.add(k)

    if r[:2] == "at":
        continue
    elif r[:7] == "between":
        s, e = r[8:].split(" and ")
        keys.add(s)
        keys.add(e)
    else:
        ds, o = r.split(" from ")
        keys.add(o)

w = len(keys)
keys = list(keys)
xcoeffs = []
xcs = []
ycoeffs = []
ycs = []
for l in ls:
    k, r = l.split(" is ")
    ik = keys.index(k)

    if r[:2] == "at":
        x, y = r[3:].split(",")

        line = np.zeros(w)
        line[ik] = 1
        xcoeffs.append(line)
        xcs.append(int(x))

        line = np.zeros(w)
        line[ik] = 1
        ycoeffs.append(line)
        ycs.append(int(y))

    elif r[:7] == "between":
        s, e = r[8:].split(" and ")
        
        is0 = keys.index(s)
        ie = keys.index(e)
        line = np.zeros(w)
        line[is0] = 0.5
        line[ie] = 0.5
        line[ik] = -1
        xcoeffs.append(line)
        xcs.append(0)

        line = np.zeros(w)
        line[is0] = 0.5
        line[ie] = 0.5
        line[ik] = -1
        ycoeffs.append(line)
        ycs.append(0)
    else:
        ds, o = r.split(" from ")
        xd, yd = stoia(ds)
        rt = (k, "from", (xd, yd), o)
        io = keys.index(o)

        line = np.zeros(w)
        line[io] = -1
        line[ik] = 1
        xcoeffs.append(line)
        xcs.append(xd)

        line = np.zeros(w)
        line[io] = -1
        line[ik] = 1
        ycoeffs.append(line)
        ycs.append(yd)

ik = keys.index("X")
xsolve = np.linalg.lstsq(np.array(xcoeffs), np.array(xcs))
ysolve = np.linalg.lstsq(np.array(ycoeffs), np.array(ycs))

print(round(xsolve[0][ik]))
print(round(ysolve[0][ik]))