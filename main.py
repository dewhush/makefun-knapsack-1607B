import os
import sys
from bisect import bisect_right


def pareto(items, W, budget, max_frontier):
    ws = [0]
    vs = [0]
    work = 0
    for w, v in items:
        work += len(ws)
        if budget is not None and work > budget:
            return None
        nws = []
        nvs = []
        appw = nws.append
        appv = nvs.append
        best = -1
        a = b = 0
        la = len(ws)
        while a < la or b < la:
            if b >= la or (a < la and ws[a] <= ws[b] + w):
                cw = ws[a]
                cv = vs[a]
                a += 1
            else:
                cw = ws[b] + w
                cv = vs[b] + v
                b += 1
                if cw > W:
                    b = la
                    continue
            if cv > best:
                if nws and nws[-1] == cw:
                    nvs[-1] = cv
                else:
                    appw(cw)
                    appv(cv)
                best = cv
        ws, vs = nws, nvs
        if max_frontier is not None and len(ws) > max_frontier:
            return None
    return vs[-1]


def dp_cap(items, W):
    dp = [0] * (W + 1)
    for w, v in items:
        dp[w:] = [a if a >= b + v else b + v for a, b in zip(dp[w:], dp)]
    return dp[W]


def dp_val(items, W, S):
    inf = 10 ** 30
    dp = [inf] * (S + 1)
    dp[0] = 0
    for w, v in items:
        dp[v:] = [a if a <= b + w else b + w for a, b in zip(dp[v:], dp)]
    ans = 0
    for val, wt in enumerate(dp):
        if wt <= W:
            ans = val
    return ans


def mitm(items, W):
    half = len(items) // 2

    def gen(part):
        pairs = [(0, 0)]
        for w, v in part:
            pairs += [(x + w, y + v) for x, y in pairs if x + w <= W]
        return pairs

    left = gen(items[:half])
    right = gen(items[half:])
    right.sort()
    bw = []
    bv = []
    best = -1
    for w, v in right:
        if v > best:
            bw.append(w)
            bv.append(v)
            best = v
    ans = 0
    for w, v in left:
        i = bisect_right(bw, W - w) - 1
        if i >= 0 and v + bv[i] > ans:
            ans = v + bv[i]
    return ans


def solve(items, W):
    # items: usable (w <= W) with v > 0
    if not items:
        return 0
    total_w = sum(w for w, v in items)
    total_v = sum(v for w, v in items)
    if total_w <= W:
        return total_v
    n = len(items)
    if W <= 10000 and n > 4 * (W + 1):
        # More than floor(W/w) items of one weight can never all be taken.
        items.sort(key=lambda x: (x[0], -x[1]))
        kept = []
        run_w = -1
        run_k = 0
        limit = 0
        for w, v in items:
            if w != run_w:
                run_w, run_k, limit = w, 0, W // w
            if run_k < limit:
                kept.append((w, v))
                run_k += 1
        items = kept
        n = len(items)
        total_v = sum(v for w, v in items)
        if sum(w for w, v in items) <= W:
            return total_v
    cap_cost = n * (W + 1) if W <= 2000000 else None
    val_cost = n * (total_v + 1) if total_v <= 2000000 else None
    dp_cost = None
    dp_is_cap = True
    for cost, is_cap in ((cap_cost, True), (val_cost, False)):
        if cost is not None and cost <= 8000000 and (dp_cost is None or cost < dp_cost):
            dp_cost, dp_is_cap = cost, is_cap
    use_pareto = dp_cost is None or (
        dp_cost > 20000 and (dp_is_cap or total_v >= 5000)
    )
    if use_pareto:
        if W <= 4000:
            # Large items first keeps the frontier smaller on random cases.
            items.sort(key=lambda x: -x[0])
        budget = dp_cost // 6 if dp_cost is not None else None
        max_frontier = 6000 if dp_cost is None and n <= 30 else None
        ans = pareto(items, W, budget, max_frontier)
        if ans is not None:
            return ans
    if dp_cost is not None:
        return dp_cap(items, W) if dp_is_cap else dp_val(items, W, total_v)
    return mitm(items, W)


def main():
    if len(sys.argv) >= 3:
        in_path, out_path = sys.argv[1], sys.argv[2]
    else:
        name = next(f for f in os.listdir("/input") if f.endswith(".in"))
        in_path = "/input/" + name
        out_path = "/output/" + name[:-3] + ".out"
    with open(in_path, "rb") as fh:
        nums = list(map(int, fh.read().split()))
    if not nums:
        answers = []
    else:
        answers = []
        i = 1
        for _ in range(nums[0]):
            n, W = nums[i], nums[i + 1]
            i += 2
            items = []
            append = items.append
            for _ in range(n):
                w, v = nums[i], nums[i + 1]
                i += 2
                if w <= W and v:
                    append((w, v))
            answers.append(str(solve(items, W)))
    with open(out_path, "w") as fh:
        fh.write("\n".join(answers))
        if answers:
            fh.write("\n")


if __name__ == "__main__":
    main()
