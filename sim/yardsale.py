"""Yard-sale model of wealth exchange (Chakraborti 2002; Boghosian et al. 2017).

Each step, random pairs meet. A fair coin decides who wins. The stake is a fraction `f`
of the POORER agent's wealth, so nobody can lose more than they have. Optional:
  tax:  each step (one round of trades, a "day"), a fraction `tax` of every agent's wealth is collected and shared equally
  bias: the richer agent wins with probability 0.5 + bias * (wealth gap / total) * n / 2, clipped to [0, 1]

Run:  python sim/yardsale.py  → out/sim/yardsale_<variant>.json + a summary print
"""
import json, os, sys
import numpy as np

OUT = os.path.join(os.path.dirname(__file__), "..", "out", "sim")


def gini(w):
    w = np.sort(w)
    n = len(w)
    return float((2 * np.arange(1, n + 1) - n - 1).dot(w) / (n * w.sum()))


def run(n=100, steps=20000, f=0.1, tax=0.0, bias=0.0, seed=1, snap_every=100, start=100.0):
    rng = np.random.default_rng(seed)
    w = np.full(n, start)
    snaps, stats = [], []
    total = w.sum()
    for t in range(steps + 1):
        if t % snap_every == 0:
            s = np.sort(w)[::-1]
            snaps.append([round(x, 3) for x in w.tolist()])
            stats.append({
                "t": t, "gini": round(gini(w), 4),
                "top1_share": round(float(s[0] / total), 4),
                "top10pct_share": round(float(s[: max(1, n // 10)].sum() / total), 4),
                "bottom50_share": round(float(s[n // 2:].sum() / total), 4),
                "richest": int(np.argmax(w)), "max": round(float(s[0]), 2),
                "below_start": int((w < start).sum()),
            })
        if t == steps:
            break
        perm = rng.permutation(n)
        a, b = perm[: n // 2], perm[n // 2:]
        stake = f * np.minimum(w[a], w[b])
        p_a = np.full(len(a), 0.5)
        if bias:
            p_a = np.clip(0.5 + bias * (w[a] - w[b]) / total * n / 2, 0, 1)
        a_wins = rng.random(len(a)) < p_a
        delta = np.where(a_wins, stake, -stake)
        w[a] += delta
        w[b] -= delta
        if tax:
            pot = tax * w
            w = w - pot + pot.sum() / n
    return {"params": dict(n=n, steps=steps, f=f, tax=tax, bias=bias, seed=seed, start=start, snap_every=snap_every),
            "stats": stats, "snaps": snaps}


VARIANTS = {
    "fair": dict(),
    "fair_fine": dict(snap_every=10),
    "fair_1000": dict(n=1000, snap_every=200),
    "tax_1pct": dict(tax=0.01),
    "tax_5pct": dict(tax=0.05),
    "bias_small": dict(bias=0.25),
    "seed2": dict(seed=2), "seed3": dict(seed=3), "seed4": dict(seed=4),
}

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    names = sys.argv[1:] or list(VARIANTS)
    for name in names:
        r = run(**VARIANTS[name])
        if r["params"]["n"] > 100:
            r["snaps"] = r["snaps"][::5]  # keep file small
        with open(os.path.join(OUT, f"yardsale_{name}.json"), "w") as fh:
            json.dump(r, fh)
        s = r["stats"]
        pick = [s[0], s[len(s) // 20], s[len(s) // 4], s[-1]]
        print(f"{name:12s} " + "  ".join(f"t={x['t']}: gini={x['gini']:.2f} top1={x['top1_share']:.0%} bot50={x['bottom50_share']:.0%} below={x['below_start']}" for x in pick))
