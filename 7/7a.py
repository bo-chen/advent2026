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

rules = {}
locs = {}

for l in ls:
    k, r = l.split(" is ")
    rules[k] = r

def locate(k):
    if k in locs:
        return locs[k]
    
    r = rules[k]
    if r[:2] == "at":
        x, y = r[3:].split(",")
        locs[k] = (int(x), int(y))
    elif r[:7] == "between":
        s, e = r[8:].split(" and ")
        xs, ys = locate(s)
        xe, ye = locate(e)
        locs[k] = ((xs + xe) / 2, (ys + ye) / 2)
    else:
        ds, o = r.split(" from ")
        xd, yd = stoia(ds)
        xo, yo = locate(o)
        locs[k] = (xd + xo, yd + yo)

    return locs[k]

print(locate("SHOVEL"))
        