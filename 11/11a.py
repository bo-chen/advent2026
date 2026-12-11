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

acc = 2026
for l in ls:
# acc = 5455 - acc if acc < 2728
    ps = l.split(" if ")
    if len(ps) > 1:
        c = ps[1]
        l, op, r = c.split(" ")
        if op == "<" and acc >= int(r):
                continue
        if op == ">" and acc <= int(r):
            continue

    e = ps[0]
    t, eq, l, op, r = e.split(" ")
    if op == "+":
        acc = acc + int(r)
    elif op == "-":
        acc = int(l) - acc

print(acc)

