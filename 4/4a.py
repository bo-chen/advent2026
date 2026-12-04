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


t = 0
for l in ls:
    for rl in range(1, len(l) + 1):
        possible = True
        if rl == len(l):
            t += rl
            break

        for ri in range(rl):
            c = 0
            curi = ri
            ri_els = []
            while curi < len(l):
                if l[curi] != '?':
                    ri_els.append(l[curi])
                c += 1
                curi = c * rl + ri
            
            if not all(x == ri_els[0] for x in ri_els):
                possible = False
                break

        if possible:
            t += rl
            break

print(t)