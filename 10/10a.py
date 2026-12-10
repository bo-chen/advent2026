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

def bfs(g):
    w = len(g[0])
    h = len(g)
    s = None

    q = []
    done = None
    for j in range(h):
        for i in range(w):
            if g[j][i] == "@":
                q.append((i, j, 0))
                done = set((i, j))
                break

    while len(q) > 0:
        n = q.pop(0)
        for d in dirs:
            np = (n[0]+d[0], n[1]+d[1])
            if np[0] < 0 or np[0] >= w or np[1] < 0 or np[1] >= h or np in done:
                continue
            done.add(np)
            nn = g[np[1]][np[0]]
            if nn == "#":
                continue
            elif nn == "S":
                return n[2] + 1
            elif nn == "." or nn == "@":
                q.append((np[0], np[1], n[2]+1))
            else:
                raise ValueError("wrong char")
    
    raise ValueError("bfs error")

t = 1
for r in rs:
    rt = 0
    for a in r:
        rt += bfs(a)
    t *= rt

print(t)
