"""Write lab-cases.json, the reference values lab-test.js checks the Kaprekar Lab page against.

The map, the exact factoring and the orbit routine are those of scripts/kaprekar_collapse.py (Supplement 60): this
program runs that file's definitions, up to its first check, and adds nothing of its own to the arithmetic.

    python3 make_lab_cases.py       a few seconds

For each shift c = 0..12 and each rule, over the starts n = 2..2000:
  iterated   x -> f(x + c) from n, run through 0 and 1
  initial    f iterated from n + c
the file holds every end cycle with its number of starts, and the number of distinct values in all orbits together.
"""
import json, os, pathlib
from collections import Counter

here = pathlib.Path(__file__).resolve().parent
src = (here.parents[2] / 'scripts' / 'kaprekar_collapse.py').read_text(encoding='utf-8')
head, mark, _ = src.partition("print('== 60.2 closed form')")
assert mark, 'kaprekar_collapse.py has changed: its first check was not found'
os.environ['PLANT'] = '0'
K = {}
exec(compile(head, 'kaprekar_collapse.py', 'exec'), K)
orbit, W = K['orbit'], K['w_prim']
memo = {}


def f(n):
    if n not in memo:
        memo[n] = K['f_direct'](n, W)
    return memo[n]


def census(step, start):
    ends, total = Counter(), 0
    for n in range(2, 2001):
        cyc, length = orbit(start(n), step)
        ends[cyc] += 1; total += length
    return {'total': total, 'ends': [[[str(v) for v in cyc], k] for cyc, k in sorted(ends.items(), key=lambda e: (-e[1], e[0]))]}


out = {'range': [2, 2000], 'iterated': {}, 'initial': {}}
for c in range(13):
    out['iterated'][c] = census(lambda x: f(x + c), lambda n: n)
    out['initial'][c] = census(f, lambda n: n + c)
(here / 'lab-cases.json').write_text(json.dumps(out, separators=(',', ':')) + '\n', encoding='utf-8')
print('wrote lab-cases.json')
