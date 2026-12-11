import math
import os
import re
import sys
import copy
import numpy as np
import sortednp as snp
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
with open(f'{source_dir}/s.txt') as fp:
    for line in fp:
        lstripped = line.strip()

        if lstripped != "":
            ls.append(lstripped)

ins = []
for l in ls:
    ps = l.split(" if ")
    
    _, _, l, op, r = ps[0].split(" ")
    if op == "+":
        r = int(r)
    if op == "-":
        l = int(l)

    if len(ps) > 1:
        _, ifop, ifr = ps[1].split(" ")
        ins.append((l, op, r, ifop, int(ifr)))
    else:
        ins.append((l, op, r, None, None))


def traverse(accs, n):
    el, eop, er, ifop, ifr = ins[n]

    naccs = None
    if eop == "+":
        naccs = accs - er
    elif eop == "-":
        naccs = el - accs
        naccs = np.flip(naccs)

    if ifop is None:
        return naccs

    elif ifop == "<":
        nai = np.searchsorted(naccs, ifr, side = "left")
        ai = np.searchsorted(accs, ifr, side = "left")

        # acc >= ifr and nacc < ifr:
        return snp.merge(accs[ai:], naccs[:nai])

    elif ifop == ">":
        nai = np.searchsorted(naccs, ifr, side = "right")
        ai = np.searchsorted(accs, ifr, side = "right")

        # acc <= ifr and nacc > ifr:
        return snp.merge(accs[:ai], naccs[nai:])


def calc():
    n = len(ins) - 1
    accs = np.array([2026])

    while n >= 0:
        accs = traverse(accs, n)
        n -= 1

        print(n + 1, len(accs))
        print(accs)
    
    return len(accs)




print(calc())

