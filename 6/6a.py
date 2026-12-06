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


cons = dict()
def add_cs(k, cs):
    if k in cons:
        for c in cs: 
            cons[k].add(c)
    else:
        cons[k] = set(cs)

for l in ls:
    k, cstr = l.split("-")
    cs = cstr.split(",")
    add_cs(k, cs)
    for c in cs:
        add_cs(c, [k])

while len(cons) > 1:
    byncons = sorted(list(cons.items()), key = lambda x: len(x[1]))
    l = len(byncons[0][1])
    shell = list(filter(lambda x: len(x[1]) == l, byncons))
    for k, cs in shell:
        cons.pop(k)
        for k2 in cs:
            s = cons[k2].remove(k)

print(cons)
