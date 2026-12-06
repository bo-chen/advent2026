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


def bfs(cur, done, ntod, d):
    ncur = []
    if len(cur) == 0:
        return ntod
    for n in cur:
        for next in cons[n]:
            if next in done:
                continue
            done.add(next)
            ntod[next] = d
            ncur.append(next)
    
    return bfs(ncur, done, ntod, d+1)

def ncoord():
    w =  math.isqrt(len(cons))

    corners = []
    for n, cs in cons.items():
        if len(cs) == 2:
            corners.append(n)

    ntodista = bfs([corners[0]], set(), {}, 1)
    ntodistb = {}
    if ntodista[corners[1]] == w - 1:
        ntodistb = bfs([corners[1]], set(), {}, 1)
    elif ntodista[corners[2]] == w - 1:
        ntodistb = bfs([corners[2]], set(), {}, 1)
    else:
        raise "Problem"

    n_coord = {}
    for n in cons:
        da, db = ntodista[n], ntodistb[n]
        n_coord[n] = ((da + db - w + 1) // 2,(da - db + w - 1) // 2)
    return n_coord

ncoord = ncoord()

v1 = (47,30)
v2 = (29,59)


dv = (v2[0]-v1[0], v2[1]-v1[1])
u1 = ncoord["1"]
u2 = ncoord["2"]
du = (u2[0]-u1[0], u2[1]-u1[1])
x1 = ncoord["2026"]
dxu1 = (x1[0]-u1[0], x1[1]-u1[1])


dms = [
    (( 1,0),(0, 1)),
    ((-1,0),(0, 1)),
    (( 1,0),(0,-1)),
    ((-1,0),(0,-1)),
    ((0, 1),( 1,0)),
    ((0,-1),( 1,0)),
    ((0, 1),(-1,0)),
    ((0,-1),(-1,0))
    ]
for dm in dms:
    if du[0] * dm[0][0] + du[1]*dm[0][1] == dv[0] and \
        du[0] * dm[1][0] + du[1]*dm[1][1] == dv[1]:

        print(f"{(dxu1[0] * dm[0][0] + dxu1[1]*dm[0][1] + v1[0], dxu1[0] * dm[1][0] + dxu1[1]*dm[1][1] + v1[1])}")
        break


