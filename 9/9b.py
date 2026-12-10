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

grid = []
for l in ls:
    grid.append(list(l))

h = len(ls)
w = len(ls[0])

l_to_cons = {
    "-": ((-1,0), (1, 0)),
    "J": ((-1,0), (0,-1)),
    "7": ((-1,0), (0, 1)),
    "|": ((0,-1), (0, 1)),
    "L": ((0,-1), (1,0)),
    "F": ((0, 1), (1, 0)), 
    }

cons_to_l = {}
for l, cs in l_to_cons.items():
    cons_to_l[cs] = l

dirs = ((-1,0), (1,0), (0,-1), (0,1))

def constraints(g, pos):
    must = []
    possible = []

    for i, d in list(enumerate(dirs)):
        np = (pos[0] + d[0], pos[1] + d[1])
        if np[0] < 0 or np[0] >= w or np[1] < 0 or np[1] >= h:
            continue

        nl = g[np[1]][np[0]]
        if nl == "#":
            continue
        
        if nl == ".":
            possible.append(d)
            continue

        rd = (-1 * d[0], -1 * d[1])
        if rd in l_to_cons[nl]:
            must.append(d)
            continue
    
    return [must, possible]

def obvious(g, pos):
    must, possible = constraints(g, pos)

    if len(must) == 2:
        return cons_to_l[tuple(sorted(must))]
    elif len(must) + len(possible) == 2:
        return cons_to_l[tuple(sorted(must + possible))]
    else:
        return "."

cont = True
while cont:
    cont = False
    for j in range(h):
        for i in range(w):
            if grid[j][i] == ".":
                nl = obvious(grid, (i, j))
                if nl != ".":
                    cont = True
                    grid[j][i] = nl


def cost(g, p):
    lc = { "|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
    gl = g[p[1]][p[0]]
    if gl in lc:
        pf = (1 + p[0] * 1000 + p[1])
        return lc[gl] * pf
    return 0

def isfull(g):
    ti = 0
    for j in range(h):
        for i in range(w):
            if g[j][i] == ".":
                return False

    return True

def cpg(g):
    return [r[:] for r in g]

splits = 0

def dfs(sg):
    # grid, pos, dir
    q = []
    node = (sg, (0, 0), (1, 0))

    while True:
        g, p, d = node
        if p == (0, 1) and d == (0, -1):
            if isfull(g):
                return g
            else:
                node = q.pop()
                continue

        np = (p[0] + d[0], p[1] + d[1])
        rd = (-1 * d[0], -1 * d[1])

        must, possible = constraints(g, np)
        if len(must) == 2:
            possible = []

        if len(must + possible) == 2:
            g[np[1]][np[0]] = cons_to_l[tuple(sorted(must + possible))]
            ds = (must + possible)
            ds.remove(rd)
            nd = ds[0]
            node = (g, np, nd)

        elif len(possible) > 1:
            for pd in possible[1:]:
                ng = cpg(g)

                ng[np[1]][np[0]] = cons_to_l[tuple(sorted(must + [pd]))]
                nd = pd
                q.append((ng, np, nd))
            
            nd = possible[0]
            g[np[1]][np[0]] = cons_to_l[tuple(sorted(must + [nd]))]
            node = (g, np, nd)

        else:
            node = q.pop()


fg = dfs(grid)

t = 0 
ti = 0
for j in range(h):
    for i in range(w):
        t += cost(fg, (i,j))
        if fg[j][i] == ".":
            ti += 1

print(t)
print(ti)



