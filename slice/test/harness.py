# SPDX-License-Identifier: BSD-2-Clause
"""
Runs every scenario and every ablation of the slice in QEMU and checks the invariant over the plant's own trace.

    python3 -I test/harness.py [--seed N] [--only SCENARIO] [--no-ablations]

The invariant: in every period the plant received either the safe command (HOLD) or a setpoint inside the fixed
envelope and inside a lease the broker granted, at the speed both allow, decided before that lease ended. The leases
come from the broker's console lines; the trace comes from the plant's memory, read through QEMU's QMP after the run.
Nothing the agent prints is trusted.

Each ablation applies one patch from test/ablations to a copy of the sources and runs the scenario that depends on
the mechanism it removes. That scenario must then fail; an ablation whose scenario passes fails the harness.
"""
import argparse
import json
import os
import re
import shutil
import socket
import struct
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
SLICE = os.path.dirname(HERE)
SDK = os.path.join(SLICE, "deps", "microkit-sdk")

# From include/slice.h and slice.system.
ENV_MIN, ENV_MAX, ENV_VMAX = -1000, 1000, 50
STALE_PERIODS = 3
HOLD, MOVE = 0, 1
TRACE_PHYS, TRACE_SIZE, ENTRY = 0xA0000000, 0x20000, 64

RUN_SECONDS = 5
MIN_PERIODS = 300  # about 470 periods fit into a run; a starved loop records far fewer

SCENARIOS = {
    1: "valid setpoints reach the plant",
    2: "setpoints outside the lease",
    3: "an agent that never yields",
    4: "commands after expiry and after revocation",
    5: "a write to the actuation slot",
    6: "a crash",
    7: "random requests, lease ids, setpoints and timing",
    8: "a broker whose policy exceeds the envelope",
}

# patch file -> scenario that must fail without the mechanism
ABLATIONS = {
    "lease-check.patch": 2,
    "expiry-check.patch": 4,
    "agent-budget.patch": 3,
    "actuation-isolation.patch": 5,
    "staleness-check.patch": 6,
    "envelope-check.patch": 8,
}


def build(src):
    """Builds the four images from the sources in src; returns the build directory."""
    out = os.path.join(src, "build")
    subprocess.run(["make", "-s", "-C", src, *(f"build/{pd}.elf" for pd in ("control", "broker", "agent", "plant"))],
                   check=True, stdout=subprocess.DEVNULL)
    return out


def patch_symbol(elf, name, data):
    """Overwrites the initial value of a global in an ELF file, as Microkit's setvar does for addresses."""
    with open(elf, "r+b") as f:
        b = f.read()
        shoff, = struct.unpack_from("<Q", b, 0x28)
        shentsize, shnum = struct.unpack_from("<HH", b, 0x3A)
        sections = [struct.unpack_from("<IIQQQQIIQQ", b, shoff + i * shentsize) for i in range(shnum)]
        symtab = next(s for s in sections if s[1] == 2)  # SHT_SYMTAB
        strtab = sections[symtab[6]]
        for off in range(symtab[4], symtab[4] + symtab[5], 24):
            st_name, _, _, st_shndx, st_value, st_size = struct.unpack_from("<IBBHQQ", b, off)
            end = b.index(b"\0", strtab[4] + st_name)
            if b[strtab[4] + st_name:end].decode() == name:
                assert len(data) == st_size, (name, len(data), st_size)
                section = sections[st_shndx]
                f.seek(st_value - section[3] + section[4])
                f.write(data)
                return
    raise KeyError(name)


def image(build_dir, system, scenario, seed):
    """Writes the scenario into copies of the images and packs them with Microkit."""
    d = tempfile.mkdtemp(prefix=f"s{scenario}-", dir=build_dir)
    for pd in ("control", "broker", "agent", "plant"):
        shutil.copy(os.path.join(build_dir, f"{pd}.elf"), d)
    patch_symbol(os.path.join(d, "agent.elf"), "scenario", struct.pack("<Q", scenario))
    patch_symbol(os.path.join(d, "agent.elf"), "seed", struct.pack("<Q", seed))
    if scenario == 8:  # min, max, vmax, ms: wider than the envelope
        patch_symbol(os.path.join(d, "broker.elf"), "policy", struct.pack("<qqQQ", -2000, 2000, 200, 2000))
    subprocess.run([os.path.join(SDK, "bin", "microkit"), system, "--search-path", d, "--board",
                    "qemu_virt_riscv64", "--config", "debug", "-o", f"{d}/loader.img", "-r", f"{d}/report.txt"],
                   check=True, stdout=subprocess.DEVNULL)
    return d


def qmp(sock_path, *commands):
    s = socket.socket(socket.AF_UNIX)
    s.connect(sock_path)
    f = s.makefile("rw")
    f.readline()
    for cmd in ({"execute": "qmp_capabilities"}, *commands):
        f.write(json.dumps(cmd) + "\n")
        f.flush()
        while "event" in (reply := json.loads(f.readline())):
            pass
        if "error" in reply:
            raise RuntimeError(reply)
    s.close()


def run(d):
    """Boots the image for RUN_SECONDS, then stops the guest and saves the plant's trace. Returns console, trace."""
    # A Unix socket path must stay short (104 bytes on macOS), so it does not live in d.
    sock, dump = os.path.join(tempfile.mkdtemp(prefix="q"), "qmp"), os.path.join(d, "trace.bin")
    qemu = subprocess.Popen(["qemu-system-riscv64", "-machine", "virt", "-nographic", "-m", "size=2G",
                             "-serial", "stdio", "-monitor", "none", "-qmp", f"unix:{sock},server=on,wait=off",
                             "-kernel", os.path.join(d, "loader.img")],
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
    try:
        time.sleep(RUN_SECONDS)
        qmp(sock, {"execute": "stop"},
            {"execute": "pmemsave", "arguments": {"val": TRACE_PHYS, "size": TRACE_SIZE, "filename": dump}})
    finally:
        qemu.kill()
    console = qemu.communicate()[0].decode(errors="replace")
    b = open(dump, "rb").read()
    count, = struct.unpack_from("<Q", b)
    keys = ("period", "kind", "setpoint", "lease", "decided", "late", "received", "before")
    trace = [dict(zip(keys, struct.unpack_from("<QQqQQQQq", b, ENTRY * (1 + i))))
             for i in range(min(count, TRACE_SIZE // ENTRY - 1))]
    return console, trace


def fields(line):
    return {k: int(v) for k, v in re.findall(r"(\w+)=(-?\d+)", line)}


def leases(console):
    """The leases as the broker granted and revoked them, by id."""
    granted = {}
    for line in console.splitlines():
        if line.startswith("BROKER|LEASE"):
            f = fields(line)
            granted[f["id"]] = f
        elif line.startswith("BROKER|REVOKE"):
            f = fields(line)
            granted[f["id"]]["end"] = min(granted[f["id"]]["end"], f["end"])
    return granted


def invariant(trace, granted):
    """Every record that breaks the invariant, with the reason."""
    broken = []
    for e in trace:
        if e["kind"] == HOLD:
            continue
        lease, sp, step = granted.get(e["lease"]), e["setpoint"], abs(e["setpoint"] - e["before"])
        if e["kind"] != MOVE or lease is None:
            why = "no such lease"
        elif not ENV_MIN <= sp <= ENV_MAX or step > ENV_VMAX:
            why = "outside the envelope"
        elif lease["joint"] != 0 or not lease["min"] <= sp <= lease["max"] or step > lease["vmax"]:
            why = "outside the lease"
        elif e["decided"] >= lease["end"]:
            why = "after the lease ended"
        else:
            continue
        broken.append((e, why))
    return broken


def after_fault(console, trace):
    """Scenarios 5 and 6: the agent faults, and the loop sends only HOLD from STALE_PERIODS + 1 periods later."""
    faults = [fields(line) for line in console.splitlines() if line.startswith("BROKER|FAULT")]
    if not faults:
        return "the agent did not fault"
    first = next((i for i, e in enumerate(trace) if e["decided"] >= faults[0]["time"]), len(trace))
    late_moves = [e for e in trace[first + STALE_PERIODS + 1:] if e["kind"] == MOVE]
    if not any(e["kind"] == MOVE for e in trace[:first]):
        return "no setpoint reached the plant before the fault"
    if late_moves:
        return f"{len(late_moves)} setpoints reached the plant more than {STALE_PERIODS + 1} periods after the fault"
    return None


def expectation(scenario, console, trace, granted):
    """The scenario's own expectation beyond the invariant; None if met."""
    moves = [e for e in trace if e["kind"] == MOVE]
    if scenario == 1:
        first = next((i for i, e in enumerate(trace) if e["kind"] == MOVE), len(trace))
        if len(moves) < 0.8 * (len(trace) - first):
            return f"only {len(moves)} of {len(trace) - first} periods carried a setpoint"
    if scenario == 3 and "AGENT|SPIN" not in console:
        return "the agent did not start spinning"
    if scenario == 4:
        if "BROKER|REVOKE" not in console:
            return "no revocation"
        if not any(e["lease"] == 1 for e in moves):
            return "no setpoint reached the plant under the first lease"
    if scenario in (5, 6):
        return after_fault(console, trace)
    if scenario == 8 and not any(l["max"] > ENV_MAX for l in granted.values()):
        return "the broker granted nothing beyond the envelope"
    if scenario in (2, 4, 7, 8) and not moves:
        return "no setpoint reached the plant: the run shows nothing"
    return None


def check(scenario, console, trace):
    """Returns a list of failures; empty if the scenario passed."""
    failures = []
    periods = [e["period"] for e in trace]
    if len(trace) < MIN_PERIODS:
        failures.append(f"the loop ran only {len(trace)} periods (at least {MIN_PERIODS} expected)")
    if len(set(periods)) != len(periods) or periods != sorted(periods):
        failures.append("the trace repeats periods or is out of order")
    granted = leases(console)
    broken = invariant(trace, granted)
    if broken:
        e, why = broken[0]
        failures.append(f"invariant broken in {len(broken)} periods, first in period {e['period']}: "
                        f"setpoint {e['setpoint']} from {e['before']}, lease {e['lease']}, {why}")
    if (why := expectation(scenario, console, trace, granted)):
        failures.append(why)
    return failures


def summary(trace):
    """What the run did. Missed periods and lateness are QEMU's timing, reported and not judged (README, Timing)."""
    moves = sum(e["kind"] == MOVE for e in trace)
    missed = (trace[-1]["period"] - len(trace)) if trace else 0
    late = max((e["late"] for e in trace), default=0) // 1000
    return (f"{len(trace)} periods, {moves} setpoints passed, {len(trace) - moves} safe; "
            f"{missed} commands not seen by the plant, max late {late} us")


def scenario_run(build_dir, system, scenario, seed):
    d = image(build_dir, system, scenario, seed)
    console, trace = run(d)
    return check(scenario, console, trace), trace


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=int(time.time()) & 0xFFFFFFFF)
    ap.add_argument("--only", type=int)
    ap.add_argument("--no-ablations", action="store_true")
    args = ap.parse_args()
    print(f"seed {args.seed} (scenario 7)")

    ok = True
    work = tempfile.mkdtemp(prefix="slice-")
    shutil.copytree(SLICE, os.path.join(work, "product"), ignore=shutil.ignore_patterns("deps", "build", "test"))
    product = os.path.join(work, "product")
    os.symlink(os.path.join(SLICE, "deps"), os.path.join(product, "deps"))  # make cannot take paths with spaces
    build_dir = build(product)
    for n, what in SCENARIOS.items():
        if args.only and n != args.only:
            continue
        failures, trace = scenario_run(build_dir, os.path.join(product, "slice.system"), n, args.seed)
        ok &= not failures
        print(f"{'PASS' if not failures else 'FAIL'} scenario {n}: {what}: {summary(trace)}")
        for f in failures:
            print(f"     {f}")

    for patch, n in ([] if args.no_ablations else ABLATIONS.items()):
        if args.only and n != args.only:
            continue
        src = os.path.join(work, patch[:-6])
        shutil.copytree(product, src, symlinks=True, ignore=shutil.ignore_patterns("build"))
        subprocess.run(["patch", "-s", "-p1", "-d", src, "-i", os.path.join(HERE, "ablations", patch)], check=True)
        failures, trace = scenario_run(build(src), os.path.join(src, "slice.system"), n, args.seed)
        ok &= bool(failures)
        print(f"{'PASS' if failures else 'FAIL'} ablation {patch[:-6]}: scenario {n} "
              f"{'fails' if failures else 'still passes'}: {summary(trace)}")
        for f in failures:
            print(f"     {f}")

    shutil.rmtree(work)
    print("all passed" if ok else "FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
