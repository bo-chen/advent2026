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
with open(f'{source_dir}/in.txt') as fp:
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


def merge_ranges(accs: list):
    na = [accs[0]]
    last_na = accs[0]
    for ln, rn in accs:
        if last_na[1] < ln - 1:
            last_na = [ln, rn]
            na.append(last_na)
        else:
            last_na = [last_na[0], max(rn, last_na[1])]
            na[-1] = last_na

    return na

def traverse(accs, n):
    el, eop, er, ifop, ifr = ins[n]
    if n == 7:
        1+1

    naccs = None
    if eop == "+":
        naccs = [[ln - er, rn - er] for ln, rn in accs]
    elif eop == "-":
        naccs = [[el - rn, el - ln] for ln, rn in accs]
        naccs.reverse()

    if ifop is None:
        return naccs

    elif ifop == "<":
        cnaccs = []
        for ln, rn in naccs:
            if ln < ifr and rn < ifr:
                cnaccs.append([ln, rn])
            elif ln >= ifr and rn >= ifr:
                continue
            else:
                cnaccs.append([ln, ifr - 1])


        caccs = []
        for ln, rn in accs:
            if ln < ifr and rn < ifr:
                continue
            elif ln >= ifr and rn >= ifr:
                caccs.append([ln, rn])
            else:
                caccs.append([ifr, rn])

        # acc >= ifr and nacc < ifr:
        return merge_ranges(cnaccs + caccs)

    elif ifop == ">":
        cnaccs = []
        for ln, rn in naccs:
            if ln <= ifr and rn <= ifr:
                continue
            elif ln > ifr and rn > ifr:
                cnaccs.append([ln, rn])
            else:
                cnaccs.append([ifr + 1, rn])

        caccs = []
        for ln, rn in accs:
            if ln <= ifr and rn <= ifr:
                caccs.append([ln, rn])
            elif ln > ifr and rn > ifr:
                continue
            else:
                caccs.append([ln, ifr])

        # acc <= ifr and nacc > ifr:
        return merge_ranges(caccs + cnaccs)


def calc():
    n = len(ins) - 1
    accs = [[2026, 2026]]

    while n >= 0:
        accs = traverse(accs, n)
        n -= 1

        t = 0
        #for ln, rn in accs:
        #    t += rn - ln + 1
        #print(n + 1, t)
        #print(accs)
        print(n+1, len(accs))
    
    t = 0
    for ln, rn in accs:
        t += rn - ln + 1

    return t


print(calc())