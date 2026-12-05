# SPDX-License-Identifier: BSD-2-Clause
"""
Draws what the plant received in three runs, from the evidence the harness reads: the plant's trace and the broker's
ledger, taken from the guest's memory.

    python3 -I test/figure.py run       # three runs in QEMU on the release kernel, seed 7; writes figure/runs.json
    python3 -I test/figure.py render    # figure/runs.json -> figure/lease.svg, without QEMU

The runs: scenario 4 (the agent goes on after its lease expires and after it is revoked), the same scenario with the
loop's expiry check removed (test/ablations/expiry-check.patch), and scenario 8 (a broker that grants beyond the
envelope). The horizontal axis counts the loop's periods; QEMU says nothing about time, so the figure claims none.
"""
import html
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SLICE = os.path.dirname(HERE)
DATA = os.path.join(SLICE, "figure", "runs.json")
SVG = os.path.join(SLICE, "figure", "lease.svg")
SEED = 7

_spec = importlib.util.spec_from_file_location("harness", os.path.join(HERE, "harness.py"))
harness = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(harness)

RUNS = (  # name, scenario, ablation patch or None, periods drawn, title
    ("expiry", 4, None, 200, "The lease expires, then a second one is revoked: from that period on, the loop holds"),
    ("ablated", 4, "expiry-check.patch", 200, "The same run without the loop's expiry check: the joint keeps moving"),
    ("envelope", 8, None, 260, "The broker grants beyond the envelope: the joint stops at the envelope"),
)


def run():
    work = tempfile.mkdtemp(prefix="figure-")
    try:
        product = os.path.join(work, "product")
        shutil.copytree(SLICE, product, ignore=shutil.ignore_patterns("deps", "build", "test", "figure"))
        os.symlink(os.path.join(SLICE, "deps"), os.path.join(product, "deps"))
        out = {"seed": SEED, "config": harness.CONFIG, "runs": {}}
        for name, scenario, patch, periods, _ in RUNS:
            src = product
            if patch:
                src = os.path.join(work, patch[:-6])
                shutil.copytree(product, src, symlinks=True, ignore=shutil.ignore_patterns("build"))
                subprocess.run(["patch", "-s", "-F0", "-p1", "-d", src, "-i", os.path.join(HERE, "ablations", patch)],
                               check=True)
            d = harness.image(harness.build(src), os.path.join(src, "slice.system"), scenario, SEED)
            trace, ledger = harness.run(d)
            out["runs"][name] = {"scenario": scenario, "ablation": patch, "trace": trace[:periods], "ledger": ledger}
            print(f"{name}: {harness.summary(trace)}")
    finally:
        shutil.rmtree(work)
    os.makedirs(os.path.dirname(DATA), exist_ok=True)
    with open(DATA, "w") as f:
        json.dump(out, f, separators=(",", ":"))


def period_at(trace, time):
    """The first period the loop decided at or after time (rdtime ticks); one past the last if none."""
    return next((e["period"] for e in trace if e["decided"] >= time), trace[-1]["period"] + 1)


# Geometry, in SVG units.
W, LEFT, RIGHT = 720, 64, 16
PANEL, GAP, TOP, STRIP = 190, 70, 34, 8
YMAX = 1200  # milliradians shown above and below zero; the envelope is at 1000


def panel(y0, name, title, data):
    trace = data["trace"]
    first, last = trace[0]["period"], trace[-1]["period"]
    x = lambda p: LEFT + (p - first) / (last - first) * (W - LEFT - RIGHT)
    y = lambda v: y0 + (YMAX - max(-YMAX, min(YMAX, v))) / (2 * YMAX) * PANEL
    out = [f'<text class="title" x="{LEFT}" y="{y0 - 14}">{html.escape(title)}</text>']

    # Leases: each from its grant until it ended, by its end, a revocation, or the next grant.
    for lease in harness.leases(data["ledger"]).values():
        a, b = period_at(trace, lease["time"]), period_at(trace, lease["end"])
        if b <= first or a > last:
            continue
        a, b = max(a, first), min(b, last)
        top, bottom = y(lease["max"]), y(lease["min"])
        tip = f'lease {lease["id"]}: {lease["min"]} to {lease["max"]} mrad, periods {a} to {b}'
        out.append(f'<rect class="lease" x="{x(a):.1f}" y="{top:.1f}" width="{x(b) - x(a):.1f}" '
                   f'height="{bottom - top:.1f}"><title>{tip}</title></rect>')
        label = f'lease {lease["id"]}' + (f' ({lease["min"]} to {lease["max"]}, beyond the axis)' if lease["max"] > YMAX else "")
        # A lease under which the loop held for a while: the agent's setpoints were more than a step from the joint.
        moved = next((e["period"] for e in trace if a <= e["period"] < b and e["kind"] == harness.MOVE), b)
        if moved - a > 5:
            out.append(f'<text class="note" x="{x(a) + 4:.1f}" y="{bottom - 19:.1f}">held at first: step too large</text>')
        ly = y(-600) if lease["max"] > YMAX else bottom - 5  # inside the band, clear of the envelope's line
        out.append(f'<text class="note" x="{x(a) + 4:.1f}" y="{ly:.1f}">{label}</text>')
    for e in data["ledger"]:
        if e["event"] == harness.REVOKE:
            px = x(period_at(trace, e["end"]))
            out.append(f'<line class="mark" x1="{px:.1f}" x2="{px:.1f}" y1="{y0}" y2="{y0 + PANEL}"/>')
            out.append(f'<text class="note" x="{px + 4:.1f}" y="{y0 + 11}">revoked</text>')

    # Axes: zero, the envelope, the frame.
    for v, cls in ((1000, "env"), (-1000, "env"), (0, "zero")):
        out.append(f'<line class="{cls}" x1="{LEFT}" x2="{W - RIGHT}" y1="{y(v):.1f}" y2="{y(v):.1f}"/>')
    out.append(f'<text class="note" x="{W - RIGHT}" y="{y(-1000) + 13:.1f}" text-anchor="end">envelope</text>')
    for v in (1000, 0, -1000):
        out.append(f'<text class="tick" x="{LEFT - 6}" y="{y(v) + 4:.1f}" text-anchor="end">{v}</text>')

    # The joint's position, as the plant reported it after each actuation.
    points = []
    for e in trace:
        pos = e["setpoint"] if e["kind"] == harness.MOVE else e["before"]
        points.append(f'{x(e["period"]):.1f},{y(pos):.1f}')
    out.append(f'<polyline class="joint" points="{" ".join(points)}"/>')

    # Below the plot: one tick per period in which the loop passed the agent's setpoint on.
    ys = y0 + PANEL + 10
    ticks = "".join(f'M{x(e["period"]):.1f} {ys}v{STRIP}' for e in trace if e["kind"] == harness.MOVE)
    out.append(f'<path class="move" d="{ticks}"/>')
    out.append(f'<text class="tick" x="{LEFT - 6}" y="{ys + STRIP}" text-anchor="end">passed</text>')
    for p in range(first - first % 50 + 50, last + 1, 50):
        out.append(f'<text class="tick" x="{x(p):.1f}" y="{ys + STRIP + 16}" text-anchor="middle">{p}</text>')
    return out


def render():
    with open(DATA) as f:
        data = json.load(f)
    height = TOP + len(RUNS) * (PANEL + GAP) + 40
    body = []
    for i, (name, _, _, _, title) in enumerate(RUNS):
        body += panel(TOP + i * (PANEL + GAP), name, title, data["runs"][name])
    caption = [f"Joint position in milliradians over the loop's periods. Gold: the lease in force, from its grant until",
               f"it ended or was revoked. Ticks: periods in which the loop passed the agent's setpoint on.",
               f'QEMU, {data["config"]} kernel, seed {data["seed"]}. The axis counts periods; the figure claims no time.']
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {height}" width="{W}" height="{height}" \
role="img" aria-labelledby="t d">
<title id="t">A lease at the loop: what the joint received</title>
<desc id="d">{html.escape(" ".join(caption))}</desc>
<style>
svg {{ --paper: #ffffff; --ink-deep: #1a1d1f; --ink: #3e4447; --muted: #6f767a; --rule: #e2e5e7; --accent: #e8a020;
  font-family: "Nunito Sans", system-ui, -apple-system, "Segoe UI", sans-serif; }}
@media (prefers-color-scheme: dark) {{
  svg {{ --paper: #121517; --ink-deep: #f1f3f4; --ink: #c5ccd0; --muted: #8b9498; --rule: #2a2f33; }}
}}
.bg {{ fill: var(--paper); }}
.title {{ fill: var(--ink-deep); font-size: 14px; font-weight: 700; }}
.note, .tick, .caption {{ fill: var(--muted); font-size: 11px; }}
.caption {{ font-size: 12px; }}
.lease {{ fill: var(--accent); fill-opacity: 0.22; stroke: var(--accent); stroke-width: 1; }}
.env {{ stroke: var(--muted); stroke-width: 1; stroke-dasharray: 4 3; }}
.zero {{ stroke: var(--rule); stroke-width: 1; }}
.mark {{ stroke: var(--muted); stroke-width: 1; }}
.joint {{ fill: none; stroke: var(--ink-deep); stroke-width: 2; stroke-linejoin: round; }}
.move {{ stroke: var(--ink); stroke-width: 1; }}
</style>
<rect class="bg" width="100%" height="100%"/>
{chr(10).join(body)}
{chr(10).join(f'<text class="caption" x="{LEFT}" y="{height - 46 + 16 * i}">{html.escape(c)}</text>' for i, c in enumerate(caption))}
</svg>
'''
    with open(SVG, "w") as f:
        f.write(svg)


if __name__ == "__main__":
    if sys.argv[1:] == ["run"]:
        run()
        render()
    elif sys.argv[1:] == ["render"]:
        render()
    else:
        sys.exit(__doc__)
