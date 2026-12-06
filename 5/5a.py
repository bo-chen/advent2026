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

bts = []
for l in ls:
    for cstr in l.split(" "):
        bts.append(cstr[1:-1])

def applybtn(n, bt):
    if bt == "bksp":
        return n // 10
    elif bt == "oct":
        return int(oct(n)[2:])
    elif len(bt) == 1:
        return n * 10 + int(bt)
    elif bt[0] == "*":
        return n * int(bt[1])
    elif bt[0] == "/":
        return n // int(bt[1])
    else:
        a = bt[0]
        b = bt[3]
        return int(re.sub(a, b, str(n)))

nums = set([0])
c = 0
for b1 in bts:
    c1 = applybtn(c, b1)
    nums.add(c1)
    for b2 in bts:
        c2 = applybtn(c1, b2)
        nums.add(c2)
        for b3 in bts:
            c3 = applybtn(c2, b3)
            nums.add(c3)

t = 0
for n in nums:
    t += n

print(t)
