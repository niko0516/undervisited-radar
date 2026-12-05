from glob import *
from json import *
from math import *
from statistics import *

S = lambda a: any(q >= 4 * (p or 1) for p, q in zip(a, a[1:]))
F = lambda a: linear_regression(range(1 - len(a), 1), [log(x or 1) for x in a])
p, = glob("/input/*")
g = [x.values() for x in load(open(p, "rb"))["games"]]
m = mean([F(d)[0] for *_, t, d in g if t > 45 and not S(d)] or [0])
k = 2 * (m > -.02) + 4 * (m > -.004) + 4 * (m > .012)
r = {}
for i, *_, v, f, e, t, d in g:
    if v < 25000:
        a = d[-t:]
        q = f * e / (v or 1) + .01
        if t < 6:
            r[i] = 5.2 - .4 * log(q) - .15 * log(mean(a) or 1) - .3 * (t < 2)
        elif not S(a):
            s, c = F(a)
            r[i] = log(1e5 - v) - c - 17 * (s - m) / (1 + 300 / len(a) ** 3) / (1 + .42 / q)
dump(sorted(r, key=r.get)[:k], open(f"/output/{p[7:-2]}out", "w"))