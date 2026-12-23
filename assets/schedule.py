"""Draw the README graphic from two minigpu-backend programs.

usage: schedule.py before.mir after.mir
  minigpuc examples/latency_bound.mir > before.mir
  minigpuc --schedule examples/latency_bound.mir > after.mir

Uses the simulator's default timing: in-order, one instruction per cycle; an
instruction waits until its inputs are ready (ld 20 cycles, mul 3, others 1).
"""
import os
import re
import sys

LATENCY = {"ld": 20, "mul": 3}


def issue_cycles(path):
    ready, now, issued = {}, 0, []
    for line in open(path):
        line = line.split(";")[0].strip()
        if not line or line.endswith(("{", "}", ":")):
            continue
        dest, _, body = line.rpartition(" = ")
        op, inputs = body.split()[0], re.findall(r"%\d+", body)
        now = max([now] + [ready.get(r, 0) for r in inputs])
        issued.append((now, op))
        if dest:
            ready[dest] = now + LATENCY.get(op, 1)
        now += 1
    return issued


def draw(rows, bar, load, idle):
    pitch, out = 8, []
    for y, row in zip((0, 44), rows):
        used = dict(row)
        for c in range(row[-1][0] + 1):
            x = c * pitch
            if c in used:
                out.append(f'<rect x="{x}" y="{y}" width="5" height="28" rx="1.5" fill="{load if used[c] == "ld" else bar}"/>')
            else:
                out.append(f'<rect x="{x + 1.5}" y="{y + 13}" width="2" height="2" rx="1" fill="{idle}"/>')
    width = (max(r[-1][0] for r in rows) + 1) * pitch - 3
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} 72" width="{width}" height="72">' + "".join(out) + "</svg>\n"


rows = [issue_cycles(p) for p in sys.argv[1:3]]
print("cycles:", *[r[-1][0] + 1 for r in rows], "instructions:", *[len(r) for r in rows])
here = os.path.dirname(os.path.abspath(__file__))
for name, colors in {"light": ("#1f2328", "#0969da", "#afb8c1"), "dark": ("#e6edf3", "#4493f8", "#484f58")}.items():
    with open(os.path.join(here, f"schedule-{name}.svg"), "w") as f:
        f.write(draw(rows, *colors))
