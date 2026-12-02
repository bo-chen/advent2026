import math
# import numpy as np
import os
import re
import sys
import copy
from functools import *
from pathlib import Path
from collections import Counter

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

ns = []
for l in ls:
    ns.append(int(l))

c = Counter(ns)
mc = c.most_common(3)
print(mc[0][0] * mc[1][0] * mc[2][0])
lc = sorted(c.items(), key=lambda x: x[1])
print(lc[0][0] * lc[1][0] * lc[2][0])
