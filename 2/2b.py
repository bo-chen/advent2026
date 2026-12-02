import math
#import numpy as np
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
with open(f'{source_dir}/s.txt') as fp:
    for line in fp:
        lstripped = line.strip()

        if lstripped != "":
            ls.append(lstripped)

se = "roygbv"
ltoi = {l: i for i, l in enumerate(se) }
co = Counter(ls[0])

i = 0
t = 1

for k, i in enumerate([0, 5, 4, 3, 2, 1]):
    t += co[se[i]] * 6 - 1

print(t)