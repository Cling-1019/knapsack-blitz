"""0/1 Knapsack Blitz solver.

Reads a batch of 0/1 knapsack cases from /input/<id>.in (falling back to
standard input when no case file is present) and writes one line per case
with the maximum achievable total value to /output/<id>.out (or standard
output in the fallback).

Input: first line T, then per case a line "N W", then N lines "weight value".
Bounds per case (guaranteed by the bounty): at least one of
  (1) n * W <= 2,000,000          (DP over capacities)
  (2) n * total value <= 2,000,000 (DP over values)
  (3) n <= 30                     (meet in the middle)
  (4) total usable weight <= W    (everything fits)
holds, where n counts usable items (weight <= W, value > 0).
The solver picks the cheapest exact method per case.
"""

import os
import sys
from bisect import bisect_right
from itertools import accumulate


def _dp_cap(items, W):
    """Max value by DP over capacities (reversed in-place loop)."""
    n = len(items)
    if n > W and W > 0:
        # At most W // w items of weight w can ever be taken; keep only
        # the best-valued ones per weight class.
        by_w = {}
        for wt, val in items:
            lst = by_w.get(wt)
            if lst is None:
                by_w[wt] = [val]
            else:
                lst.append(val)
        pruned = []
        for wt, vals in by_w.items():
            k = W // wt
            if len(vals) > k:
                vals.sort(reverse=True)
                vals = vals[:k]
            pruned.extend((wt, v) for v in vals)
        items = pruned
    dp = [0] * (W + 1)
    for wt, val in items:
        if val == 0:
            continue
        for w in range(W, wt - 1, -1):
            nv = dp[w - wt] + val
            if nv > dp[w]:
                dp[w] = nv
    return dp[W]


def _dp_val(items, W, tot_v):
    """Max value by DP over values: dp[v] = min weight to reach value v."""
    inf = 1 << 62
    dp = [inf] * (tot_v + 1)
    dp[0] = 0
    for wt, val in items:
        if val == 0:
            continue
        for v in range(tot_v, val - 1, -1):
            nw = dp[v - val] + wt
            if nw < dp[v]:
                dp[v] = nw
    return next((v for v in range(tot_v, -1, -1) if dp[v] <= W), 0)


def _mitm(items, W):
    """Meet in the middle for n <= 30."""
    n = len(items)
    h = n // 2
    a = items[:h]
    b = items[h:]
    subs = [(0, 0)]
    for wt, val in b:
        subs += [(w + wt, v + val) for w, v in subs if w + wt <= W]
    subs.sort()
    bw = []
    bv = []
    best = -1
    for w, v in subs:
        if v > best:
            best = v
            bw.append(w)
            bv.append(v)
    ans = 0
    subs_a = [(0, 0)]
    for wt, val in a:
        subs_a += [(w + wt, v + val) for w, v in subs_a if w + wt <= W]
    for w, v in subs_a:
        i = bisect_right(bw, W - w) - 1
        if i >= 0:
            tot = v + bv[i]
            if tot > ans:
                ans = tot
    return ans


def _frontier(items, W):
    """Pareto-frontier DP: keep (weight, value) pairs no other beats."""
    fr = [(0, 0)]
    for wt, val in items:
        if val == 0:
            continue
        cand = [(w + wt, v + val) for w, v in fr if w + wt <= W]
        if not cand:
            continue
        merged = sorted(fr + cand)
        ws = [p[0] for p in merged]
        vs = [p[1] for p in merged]
        runmax = list(accumulate(vs, max))
        fr = [(w, v) for w, v, rm, pr in
              zip(ws, vs, runmax, [-1] + runmax[:-1])
              if v == rm and rm > pr]
    return fr[-1][1] if fr else 0


def solve_case(items, W):
    """items: list of (weight, value). Returns the exact max total value."""
    usable = [(w, v) for w, v in items if w <= W and v > 0]
    n = len(usable)
    if n == 0:
        return 0
    total_w = 0
    total_v = 0
    for w, v in usable:
        total_w += w
        total_v += v
    if total_w <= W:
        return total_v
    if n <= 30:
        return _mitm(usable, W)
    nw = n * W
    nv = n * total_v
    if nw <= nv:
        if nw <= 2000000:
            return _dp_cap(usable, W)
        return _frontier(usable, W)
    if nv <= 2000000:
        return _dp_val(usable, W, total_v)
    return _frontier(usable, W)


def main():
    in_id = None
    try:
        names = os.listdir('/input')
    except OSError:
        names = []
    infiles = [x for x in names if x.endswith('.in')]
    if infiles:
        in_id = infiles[0][:-3]
        with open('/input/' + infiles[0], 'rb') as f:
            data = f.read()
    else:
        data = sys.stdin.buffer.read()
    nums = list(map(int, data.split()))
    t = nums[0]
    idx = 1
    out = []
    for _ in range(t):
        n = nums[idx]
        w = nums[idx + 1]
        idx += 2
        pairs = nums[idx:idx + 2 * n]
        idx += 2 * n
        items = list(zip(pairs[0::2], pairs[1::2]))
        out.append(str(solve_case(items, w)))
    text = '\n'.join(out) + '\n'
    if in_id is not None:
        os.makedirs('/output', exist_ok=True)
        with open('/output/' + in_id + '.out', 'w') as f:
            f.write(text)
    else:
        sys.stdout.write(text)


if __name__ == '__main__':
    main()
