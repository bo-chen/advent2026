import math
import os
import re
import sys
import copy
from functools import *
from pathlib import Path
import heapq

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
        ls.append(lstripped)
ls.append("")

# region, area, line, char
rs : list[list[list[str]]] = []

raw_r = []
for l in ls:
    if l == "":
        rstart = 1
        newr = []
        for i in range(1, len(raw_r[0])):
            is_cut = True
            for j in range(len(raw_r)):
                if raw_r[j][i] != "#":
                    is_cut = False
                    break
            if is_cut:
                newa = []
                for j in range(1, len(raw_r) - 1):
                    newa.append(raw_r[j][rstart:i])
                rstart = i + 1
                newr.append(newa)
        rs.append(newr)
        raw_r = []
    else:
        raw_r.append(l)


dirs = ((1, 0), (-1, 0), (0, -1), (0, 1))

def pbfs(gs):
    w = len(gs[0][0])
    h = len(gs[0])
    nas = len(gs)

    pq = []
    starts = []
    for g in gs:
        for j in range(h):
            for i in range(w):
                if g[j][i] == "@":
                    starts.append((i, j))
    heapq.heappush(pq, (0, 0, starts))
    done = set([tuple(starts)])

    while pq:
        _, dist, ns = heapq.heappop(pq)
        for d in dirs:
            nps = []
            for n in ns:
                nps.append((n[0]+d[0], n[1]+d[1]))

            stuck = 0
            mfromend = 0
            for k in range(nas):
                np = nps[k]
                if np[0] < 0 or np[0] >= w or np[1] < 0 or np[1] >= h:
                    stuck += 1
                    nps[k] = ns[k]
                else: 
                    nn = gs[k][np[1]][np[0]]
                    if nn == "#":
                        nps[k] = ns[k]
                        stuck += 1
                    elif nn not in (".", "@", "S"):
                        raise ValueError("wrong char")
                mfromend = max(w - 1 - nps[k][0] + h - 1 - nps[k][1], mfromend)
            
            nps = tuple(nps)
            if stuck == nas:
                continue
            elif mfromend == 0:
                return dist + 1
            elif nps in done:
                continue
            else:
                done.add(tuple(nps))
                heapq.heappush(pq, (dist + 1 + mfromend, dist + 1, nps))
    
    raise ValueError("bfs error")

t = 1
for r in rs:
    s = pbfs(r)
    t *= s
    print(s)

print(t)
