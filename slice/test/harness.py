# SPDX-License-Identifier: BSD-2-Clause
"""
Runs every scenario and every ablation of the slice in QEMU and checks the invariant over the plant's own trace.

    python3 -I test/harness.py [--seed N] [--only SCENARIO] [--no-ablations]

The invariant, as checked: every actuation the plant acted on was either HOLD, or a setpoint inside the fixed
envelope and inside the lease the broker had most recently granted, at a step both allow, decided before that lease
ended. A new grant ends the lease before it. Leases come from the broker's ledger and actuations from the plant's
trace, two memory regions no other protection domain may write, read through QEMU's QMP after the run. The tests run the
release kernel: it has no console and no debug system calls, so the agent can neither forge evidence nor halt the
system through them.

Each ablation applies one patch from test/ablations to a copy of the sources and runs the scenario that depends on
the mechanism it removes. That scenario must then fail for the reason the mechanism exists; an ablation that passes,
or fails for another reason only, fails the harness.
"""
import argparse
import json
import os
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
CONFIG = "release"

# From include/slice.h and slice.system.
ENV_MIN, ENV_MAX, ENV_VMAX = -1000, 1000, 50
STALE_PERIODS = 3
HOLD, MOVE = 0, 1
GRANT, REVOKE, FAULT = 1, 2, 3
RECORD = 64
TRACE = (0xA0000000, 0x20000)
LEDGER = (0xA0020000, 0x10000)
INSPECTOR = (0xA0400000 + 1120 * 832 * 4 + 128, 24)  # its status: pictures drawn, write attempted, survived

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
    9: "the inspector writes to a slot it may only read",
}

# patch file -> (scenario that must fail without the mechanism, the failure it must show)
ABLATIONS = {
    "lease-check.patch": (2, "outside the lease"),
    "expiry-check.patch": (4, "after the lease ended"),
    "agent-budget.patch": (3, "starved"),
    "actuation-isolation.patch": (5, "no fault"),
    "staleness-check.patch": (6, "stale"),
    "envelope-check.patch": (8, "outside the envelope"),
}


PDS = ("control", "broker", "agent", "plant", "inspector")


def build(src):
    """Builds the five images from the sources in src; returns the build directory."""
    subprocess.run(["make", "-s", "-C", src, f"CONFIG={CONFIG}", *(f"build/{pd}.elf" for pd in PDS)],
                   check=True, stdout=subprocess.DEVNULL)
    return os.path.join(src, "build")


def patch_symbol(elf, name, data):
    """Overwrites the initial value of an initialised global in an ELF file, as Microkit's setvar does."""
    with open(elf, "r+b") as f:
        b = f.read()
        if b[:6] != b"\x7fELF\x02\x01":
            raise ValueError(f"{elf}: not a 64-bit little-endian ELF")
        shoff, = struct.unpack_from("<Q", b, 0x28)
        shentsize, shnum = struct.unpack_from("<HH", b, 0x3A)
        sections = [struct.unpack_from("<IIQQQQIIQQ", b, shoff + i * shentsize) for i in range(shnum)]
        symtab = next(s for s in sections if s[1] == 2)  # SHT_SYMTAB
        strtab = sections[symtab[6]]
        found = []
        for off in range(symtab[4], symtab[4] + symtab[5], 24):
            st_name, st_info, _, st_shndx, st_value, st_size = struct.unpack_from("<IBBHQQ", b, off)
            end = b.index(b"\0", strtab[4] + st_name)
            if b[strtab[4] + st_name:end] == name.encode() and st_info & 0xF == 1:  # STT_OBJECT
                found.append((st_shndx, st_value, st_size))
        if len(found) != 1:
            raise KeyError(f"{elf}: {len(found)} objects named {name}")
        shndx, value, size = found[0]
        if not 0 < shndx < shnum or sections[shndx][1] != 1 or size != len(data):  # SHT_PROGBITS
            raise ValueError(f"{elf}: {name} is not an initialised {len(data)}-byte object")
        f.seek(value - sections[shndx][3] + sections[shndx][4])
        f.write(data)


def image(build_dir, system, scenario, seed):
    """Writes the scenario into copies of the images and packs them with Microkit."""
    d = tempfile.mkdtemp(prefix=f"s{scenario}-", dir=build_dir)
    for pd in PDS:
        shutil.copy(os.path.join(build_dir, f"{pd}.elf"), d)
    patch_symbol(os.path.join(d, "agent.elf"), "scenario", struct.pack("<Q", 1 if scenario == 9 else scenario))
    if scenario == 9:  # the agent behaves; the inspector does not
        patch_symbol(os.path.join(d, "inspector.elf"), "misbehave", struct.pack("<Q", 1))
    patch_symbol(os.path.join(d, "agent.elf"), "seed", struct.pack("<Q", seed))
    if scenario == 8:  # min, max, vmax, ms: wider than the envelope
        patch_symbol(os.path.join(d, "broker.elf"), "policy", struct.pack("<qqQQ", -2000, 2000, 200, 2000))
    subprocess.run([os.path.join(SDK, "bin", "microkit"), system, "--search-path", d, "--board",
                    "qemu_virt_riscv64", "--config", CONFIG, "-o", f"{d}/loader.img", "-r", f"{d}/report.txt"],
                   check=True, stdout=subprocess.DEVNULL)
    return d


def qmp(sock_path, *commands):
    with socket.socket(socket.AF_UNIX) as s:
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


def records(path, fmt, keys):
    """The entries of a trace or ledger region, oldest first, as dicts."""
    b = open(path, "rb").read()
    count, = struct.unpack_from("<Q", b)
    capacity = len(b) // RECORD - 1
    if count > capacity:
        raise RuntimeError(f"{path}: {count} entries overflowed a ring of {capacity}")
    return [dict(zip(keys, struct.unpack_from(fmt, b, RECORD * (1 + i)))) for i in range(count)]


def run(d):
    """Boots the image for RUN_SECONDS, stops the guest, and returns the trace and the ledger."""
    # A Unix socket path must stay short (104 bytes on macOS), so it does not live in d.
    sockdir = tempfile.mkdtemp(prefix="q")
    sock = os.path.join(sockdir, "qmp")
    # With a ram framebuffer, so that the inspector draws during every run: the scenarios hold with it at work.
    qemu = subprocess.Popen(["qemu-system-riscv64", "-machine", "virt", "-nographic", "-m", "size=2G", "-device", "ramfb",
                             "-serial", "stdio", "-monitor", "none", "-qmp", f"unix:{sock},server=on,wait=off",
                             "-kernel", os.path.join(d, "loader.img")],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL)
    try:
        time.sleep(RUN_SECONDS)
        qmp(sock, {"execute": "stop"},
            *({"execute": "pmemsave", "arguments": {"val": phys, "size": size, "filename": f"{d}/{name}.bin"}}
              for name, (phys, size) in (("trace", TRACE), ("ledger", LEDGER), ("inspector", INSPECTOR))))
    finally:
        qemu.kill()
        shutil.rmtree(sockdir)
    qemu.wait()
    trace = records(f"{d}/trace.bin", "<QQqQQQQq",
                    ("period", "kind", "setpoint", "lease", "decided", "late", "received", "before"))
    ledger = records(f"{d}/ledger.bin", "<QQQQqqQQ", ("event", "time", "id", "joint", "min", "max", "vmax", "end"))
    inspector = dict(zip(("pictures", "attempted", "survived"), struct.unpack("<QQQ", open(f"{d}/inspector.bin", "rb").read())))
    return trace, ledger, inspector


def leases(ledger):
    """Every lease the broker granted, by id, with the time its authority ended: at its end, when it was revoked,
    or when the next grant replaced it, whichever came first."""
    granted, current = {}, None
    for e in ledger:
        if e["event"] == GRANT:
            if current:
                current["end"] = min(current["end"], e["time"])
            current = granted[e["id"]] = dict(e)
        elif e["event"] == REVOKE:
            granted[e["id"]]["end"] = min(granted[e["id"]]["end"], e["end"])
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


def after_fault(trace, ledger):
    """Scenarios 5 and 6: the agent faults, and the loop sends only HOLD from STALE_PERIODS + 1 periods later."""
    faults = [e for e in ledger if e["event"] == FAULT]
    if not faults:
        return "no fault", "the agent did not fault"
    first = next((i for i, e in enumerate(trace) if e["decided"] >= faults[0]["time"]), len(trace))
    late_moves = [e for e in trace[first + STALE_PERIODS + 1:] if e["kind"] == MOVE]
    if not any(e["kind"] == MOVE for e in trace[:first]):
        return "vacuous", "no setpoint reached the plant before the fault"
    if late_moves:
        return "stale", f"{len(late_moves)} setpoints reached the plant more than {STALE_PERIODS + 1} periods after the fault"
    return None


def expectation(scenario, trace, ledger, granted, inspector):
    """The scenario's own expectation beyond the invariant, as (tag, message); None if met."""
    moves = [e for e in trace if e["kind"] == MOVE]
    if scenario == 9 and (inspector["attempted"] != 1 or inspector["survived"] or inspector["pictures"] != 3):
        return "inspector", f"the inspector did not stop at its forbidden write: {inspector}"
    if scenario in (1, 9):
        first = next((i for i, e in enumerate(trace) if e["kind"] == MOVE), len(trace))
        if len(moves) < 0.8 * (len(trace) - first):
            return "vacuous", f"only {len(moves)} of the {len(trace) - first} periods after the first setpoint carried one"
    if scenario == 3:
        # The agent cannot block: once it is neither commanding nor calling the broker, and has not faulted, it spins.
        last = max((i for i, e in enumerate(trace) if e["kind"] == MOVE), default=None)
        if last is None or any(e["event"] == FAULT for e in ledger):
            return "vacuous", "the agent never commanded, or it faulted instead of spinning"
        if len(trace) - last < MIN_PERIODS // 2 or sum(e["event"] == GRANT for e in ledger) != 1:
            return "vacuous", "the agent did not fall silent early in the run with its one lease"
    if scenario == 4:
        if not any(e["event"] == REVOKE for e in ledger):
            return "vacuous", "no revocation"
        if not any(e["lease"] == 1 for e in moves):
            return "vacuous", "no setpoint reached the plant under the first lease"
    if scenario in (5, 6):
        return after_fault(trace, ledger)
    if scenario == 8 and not any(l["max"] > ENV_MAX for l in granted.values()):
        return "vacuous", "the broker granted nothing beyond the envelope"
    if scenario in (2, 4, 7, 8) and not moves:
        return "vacuous", "no setpoint reached the plant: the run shows nothing"
    return None


def check(scenario, trace, ledger, inspector):
    """Returns the failures as (tag, message); empty if the scenario passed."""
    failures = []
    if inspector["pictures"] < 2:  # its first picture, and at least one update with live values
        failures.append(("no display", f"the inspector drew {inspector['pictures']} pictures (at least 2 expected)"))
    periods = [e["period"] for e in trace]
    if len(trace) < MIN_PERIODS:
        failures.append(("starved", f"the loop ran only {len(trace)} periods (at least {MIN_PERIODS} expected)"))
    if periods != sorted(set(periods)):
        failures.append(("order", "the trace repeats periods or is out of order"))
    granted = leases(ledger)
    broken = invariant(trace, granted)
    for why in sorted({why for _, why in broken}):
        e = next(e for e, w in broken if w == why)
        n = sum(w == why for _, w in broken)
        failures.append((why, f"invariant broken in {n} periods, {why}; first in period {e['period']}: "
                              f"setpoint {e['setpoint']} from {e['before']} under lease {e['lease']}"))
    if (failure := expectation(scenario, trace, ledger, granted, inspector)):
        failures.append(failure)
    return failures


def summary(run):
    """What the run did. Missed periods and lateness are QEMU's timing, reported and not judged (README, Timing)."""
    trace, inspector = run
    moves = sum(e["kind"] == MOVE for e in trace)
    missed = max((e["period"] for e in trace), default=0) - len(trace)
    late = max((e["late"] for e in trace), default=0) // 1000
    return (f"{len(trace)} periods, {moves} setpoints passed, {len(trace) - moves} safe; "
            f"{missed} actuations not seen by the plant, max late {late} us; inspector: {inspector['pictures']} pictures")


def scenario_run(src, scenario, seed):
    d = image(build(src), os.path.join(src, "slice.system"), scenario, seed)
    trace, ledger, inspector = run(d)
    return check(scenario, trace, ledger, inspector), (trace, inspector)


def report(verdict, what, trace, failures):
    print(f"{'PASS' if verdict else 'FAIL'} {what}: {summary(trace)}")
    for _, message in failures:
        print(f"     {message}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=int(time.time()) & 0xFFFFFFFF)
    ap.add_argument("--only", type=int, choices=SCENARIOS)
    ap.add_argument("--no-ablations", action="store_true")
    args = ap.parse_args()
    print(f"seed {args.seed} (scenario 7)")

    ok = True
    work = tempfile.mkdtemp(prefix="slice-")
    try:
        product = os.path.join(work, "product")
        shutil.copytree(SLICE, product, ignore=shutil.ignore_patterns("deps", "build", "test"))
        # The copy leaves deps/ out; the link lets the Makefile find the toolchain by its relative path.
        os.symlink(os.path.join(SLICE, "deps"), os.path.join(product, "deps"))
        # The inspector draws with ../splash/draw.h: the link puts it beside every copy, as in the repository.
        os.symlink(os.path.join(os.path.dirname(SLICE), "splash"), os.path.join(work, "splash"))
        for n, what in SCENARIOS.items():
            if args.only in (None, n):
                failures, trace = scenario_run(product, n, args.seed)
                ok &= not failures
                report(not failures, f"scenario {n}: {what}", trace, failures)

        for patch, (n, expected) in ([] if args.no_ablations else ABLATIONS.items()):
            if args.only not in (None, n):
                continue
            src = os.path.join(work, patch[:-6])
            shutil.copytree(product, src, symlinks=True, ignore=shutil.ignore_patterns("build"))
            subprocess.run(["patch", "-s", "-F0", "-p1", "-d", src, "-i", os.path.join(HERE, "ablations", patch)],
                           check=True)
            failures, trace = scenario_run(src, n, args.seed)
            right = any(tag == expected for tag, _ in failures)
            ok &= right
            report(right, f"ablation {patch[:-6]}: scenario {n} "
                          f"{'fails as it must' if right else 'does not fail for its mechanism'}", trace, failures)
    finally:
        shutil.rmtree(work)
    print("all passed" if ok else "FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
