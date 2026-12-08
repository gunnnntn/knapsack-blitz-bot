"""0/1 Knapsack Blitz solver -- exact, stdlib only.

Reads one batch from /input/<id>.in, writes answers to /output/<id>.out.
Per case, dispatches to the cheapest exact method the case's bounds allow:
all-fit sum, capacity DP, value DP, or meet-in-the-middle.

Speed notes (CPU time is the ranking metric):
- Input is parsed once with map(int, data.split()) over the raw bytes.
- Zero-value items are dropped (they can never raise the total).
- Same-weight reduction: among items of equal weight only the
  W//w largest values can ever be used (any optimal solution using m of
  them uses the m largest; m <= W//w), so the rest are dropped.
- DP inner loops run as single list comprehensions per item, so the
  per-cell work stays in C-level loops as much as pure Python allows.
"""

import os
from bisect import bisect_right


def dp_capacity(items, W):
    """Max value with capacity W. items: list of (weight, value).
    Single comprehension per item: zip pairs dp[wt+i] with dp[i] and the
    right-hand side is fully built before assignment, so each item is
    used at most once. (Benchmarked ~2.3x faster than a shifted-list
    plus map(max, ...) formulation.)"""
    dp = [0] * (W + 1)
    for wt, v in items:
        dp[wt:] = [a if a >= b + v else b + v for a, b in zip(dp[wt:], dp)]
    return dp[W]


def dp_value(items, W, V):
    """Min weight to reach each exact total value; answer is the largest
    value reachable with weight <= W. items: list of (weight, value).
    No explicit INF cap is needed in the update: dp entries are at most
    W+1, so any b+wt above W+1 always loses to a (which is <= W+1)."""
    inf = W + 1
    dp = [inf] * (V + 1)
    dp[0] = 0
    for wt, v in items:
        dp[v:] = [a if a <= b + wt else b + wt for a, b in zip(dp[v:], dp)]
    best = V
    while best > 0 and dp[best] > W:
        best -= 1
    return best


def meet_in_middle(items, W):
    """Exact meet-in-the-middle for n <= 30."""
    n = len(items)
    h = n // 2
    left = [(0, 0)]
    for wt, v in items[:h]:
        left += [(w + wt, val + v) for w, val in left]
    right = [(0, 0)]
    for wt, v in items[h:]:
        right += [(w + wt, val + v) for w, val in right]
    right.sort()
    rw = []
    rv = []
    best = -1
    for w, v in right:
        if v > best:
            best = v
            rw.append(w)
            rv.append(v)
    ans = 0
    for w, v in left:
        if w > W:
            continue
        i = bisect_right(rw, W - w) - 1
        if i >= 0:
            tot = v + rv[i]
            if tot > ans:
                ans = tot
    return ans


def solve_case(items, W):
    """items: usable pairs (1 <= w <= W, v >= 0). Returns max total value."""
    if not items or W <= 0:
        return 0
    total_w = 0
    total_v = 0
    for w, v in items:
        total_w += w
        total_v += v
    if total_w <= W:
        return total_v
    # Same-weight reduction (exact): for one weight, only the W//w
    # largest values can be used; drop the rest and all zero values.
    groups = {}
    for w, v in items:
        if v:
            if w in groups:
                groups[w].append(v)
            else:
                groups[w] = [v]
    filt = []
    for w, vals in groups.items():
        k = W // w
        if len(vals) > k:
            vals.sort(reverse=True)
            vals = vals[:k]
        for v in vals:
            filt.append((w, v))
    n = len(filt)
    if n == 0:
        return 0
    V = 0
    for _, v in filt:
        V += v
    cap_cost = n * (W + 1)
    val_cost = n * (V + 1)
    if n <= 30:
        mitm_cost = 1 << ((n + 1) // 2 + 3)
    else:
        mitm_cost = 1 << 62
    if cap_cost <= val_cost and cap_cost <= mitm_cost:
        return dp_capacity(filt, W)
    if val_cost <= mitm_cost:
        return dp_value(filt, W, V)
    return meet_in_middle(filt, W)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [nm for nm in os.listdir(in_dir) if nm.endswith(".in")]
    name = names[0]
    stem = name[:-3]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    pos = 1
    T = nums[0]
    out_lines = []
    for _ in range(T):
        N = nums[pos]
        W = nums[pos + 1]
        pos += 2
        items = []
        if N:
            if W > 0:
                for _ in range(N):
                    w = nums[pos]
                    v = nums[pos + 1]
                    pos += 2
                    if w <= W:
                        items.append((w, v))
            else:
                pos += 2 * N
        out_lines.append(str(solve_case(items, W)))
    with open(os.path.join(out_dir, stem + ".out"), "w") as f:
        f.write("\n".join(out_lines))
        f.write("\n")


if __name__ == "__main__":
    main()
