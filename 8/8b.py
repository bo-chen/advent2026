import math
#import numpy as np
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

seed = ls[0].split(": ")[1]
pstart = int(ls[1].split(": ")[1]) + 100000000000000
plen = int(ls[2].split(": ")[1])

len_needed = pstart+plen

def findc(i):
    if i < len(seed):
        return seed[i]

    trii = i - len(seed)
    row = int((math.sqrt(8 * trii + 1) - 1) / 2)
    i_in_row = trii - row * (row + 1) // 2

    return findc(row + row - i_in_row)

pwd = []
for i in range(pstart -1, pstart + plen - 1):
    pwd.append(findc(i))

print("".join(pwd))

