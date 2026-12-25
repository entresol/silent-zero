#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Boots the chain of `make chain` in QEMU's "virt" machine and records it: OpenSBI, this loader, Microkit's loader,
seL4 with MCS and the slice's protection domains.

As record_hifive.py: a debugger stops QEMU each time the loader has finished a picture (zos_frame_shown), copies the
framebuffer out of guest memory and lets QEMU go on; the serial console is recorded with the time each piece arrived.
"virt" also shows the framebuffer on its display, so at the end the screen is taken once more through the QEMU monitor,
to show what it holds while the slice runs. Writes recording-chain/: serial.log, frame-NN.png, screen-end.png and
events.json. Needs the xPack RISC-V GCC's gdb (riscv-none-elf-gdb, ../slice/deps) and Pillow; run `make chain` first.

With --tamper the loader gets an image with one flipped payload bit and must stop before Microkit's loader.

With --inspector the recording goes on for twelve seconds after the loop has started, and from the loader's jump on
the screen is taken through the monitor four times a second (a picture identical to the one before is dropped): the
inspector taking over the display and its live values. Writes recording-inspector/. --inspector-crash does the same
with the image of scenario 9 of the slice's harness, in which the inspector writes to a slot it may only read after
its third picture; it must be stopped there, and the monitor reports the fault. Writes recording-inspector-crash/."""
import json, os, selectors, shutil, socket, subprocess, sys, tempfile, time
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
TAMPER = "--tamper" in sys.argv
CRASH = "--inspector-crash" in sys.argv
WATCH = CRASH or "--inspector" in sys.argv
OUT = HERE / ("recording-chain-tampered" if TAMPER else "recording-inspector-crash" if CRASH else
              "recording-inspector" if WATCH else "recording-chain")
OUT.mkdir(exist_ok=True)
for f in OUT.glob("*"):
    f.unlink()
W, H, FB = 1120, 832, 0x81000000                       # as in loader.c
XPACK = HERE.parent / "slice" / "deps" / "riscv-gcc" / "bin"
tool = lambda name: shutil.which(f"riscv-none-elf-{name}") or str(XPACK / f"riscv-none-elf-{name}")
image = HERE / "chain" / "slice.zimg"
if TAMPER:   # past the zOS and Linux headers, into Microkit's loader
    data = bytearray(image.read_bytes()); data[200] ^= 1
    image = OUT / "tampered.zimg"; image.write_bytes(data)
if CRASH:   # the slice's debug build, with the inspector's switch set as the harness sets it for scenario 9
    SLICE = HERE.parent / "slice"
    sys.path.insert(0, str(SLICE / "test"))
    from harness import patch_symbol
    tmp = Path(tempfile.mkdtemp(prefix="crash-"))
    for elf in (SLICE / "build").glob("*.elf"):
        shutil.copy(elf, tmp)
    patch_symbol(str(tmp / "inspector.elf"), "misbehave", (1).to_bytes(8, "little"))
    subprocess.run([str(SLICE / "deps" / "microkit-sdk" / "bin" / "microkit"), str(SLICE / "slice.system"), "--search-path",
                    str(tmp), "--board", "qemu_virt_riscv64", "--config", "debug", "-o", str(tmp / "loader.img"),
                    "-r", str(tmp / "report.txt")], check=True, stdout=subprocess.DEVNULL)
    (tmp / "slice.bin").write_bytes((tmp / "loader.img").read_bytes()[64:])   # as `make chain`: drop the U-Boot header
    subprocess.run([sys.executable, "-I", str(HERE / "mkimage.py"), str(tmp / "slice.bin"), str(OUT / "crash.zimg"), "128"],
                   check=True, stdout=subprocess.DEVNULL)
    shutil.rmtree(tmp)
    image = OUT / "crash.zimg"
nm = subprocess.check_output([tool("nm"), str(HERE / "chain" / "loader.elf")], text=True)
shown = next(l.split()[0] for l in nm.splitlines() if l.endswith(" zos_frame_shown"))

sock = os.path.relpath(OUT / "monitor.sock", HERE)    # relative: the monitor splits a path at spaces
cmd = ["qemu-system-riscv64", "-machine", "virt", "-m", "2G", "-display", "none", "-device", "ramfb",
       "-kernel", "chain/loader.elf", "-device", f"loader,file={os.path.relpath(image, HERE)},addr=0x8fffff80,force-raw=on",
       "-serial", "stdio", "-monitor", f"unix:{sock},server,nowait", "-gdb", "tcp:127.0.0.1:12346", "-S"]
qemu = subprocess.Popen(cmd, cwd=HERE, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
gdb_script = OUT / "capture.gdb"
gdb_script.write_text(f"""set pagination off
set confirm off
set architecture riscv:rv64
target remote 127.0.0.1:12346
set $n = 0
break *0x{shown}
commands
silent
set $n = $n + 1
eval "dump binary memory {OUT.name}/frame-%02d.raw {FB:#x} {FB + W * H * 4:#x}", $n
eval "shell echo %d >> {OUT.name}/frames.txt", $n
continue
end
continue
""")
time.sleep(0.5)
gdb = subprocess.Popen([tool("gdb"), "-batch", "-x", str(gdb_script)], cwd=HERE, stdin=subprocess.DEVNULL,   # relative paths: gdb splits at spaces
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

start, events, raw, end_at, frames_seen = time.monotonic(), [], bytearray(), None, 0
mon, shots, next_shot = None, [], 0.0
sel = selectors.DefaultSelector(); sel.register(qemu.stdout, selectors.EVENT_READ)
marks = [b"CONTROL|INFO: running", b"halt: image rejected"]
try:
    while time.monotonic() - start < 40:
        for key, _ in sel.select(timeout=0.02):
            data = os.read(key.fileobj.fileno(), 65536)
            if data:
                raw.extend(data); events.append(["serial", time.monotonic() - start, data.decode("utf-8", "replace")])
        if (OUT / "frames.txt").exists():
            n = len((OUT / "frames.txt").read_text().split())
            for i in range(frames_seen + 1, n + 1):
                events.append(["frame", time.monotonic() - start, f"frame-{i:02d}.png"])
            frames_seen = n
        if end_at is None and any(m in raw for m in marks):
            end_at = time.monotonic() - start
        if end_at is not None and time.monotonic() - start > end_at + (1.0 if TAMPER else 12.0 if WATCH else 3.0):
            break
        now = time.monotonic() - start
        if WATCH and b"\njump" in raw and now >= next_shot:
            if mon is None:
                mon = socket.socket(socket.AF_UNIX); mon.connect(str(HERE / sock)); mon.setblocking(False)
            shot = OUT / f"shot-{len(shots) + 1:03d}.ppm"
            mon.send(f"screendump {os.path.relpath(shot, HERE)}\n".encode())
            shots.append((now, shot)); next_shot = now + 0.25
        if mon is not None:
            try:
                mon.recv(65536)
            except BlockingIOError:
                pass
    if mon is not None:
        mon.close()
    mon = socket.socket(socket.AF_UNIX); mon.connect(str(HERE / sock)); mon.settimeout(3)
    mon.recv(4096)
    mon.send(f"screendump {os.path.relpath(OUT / 'screen-end.ppm', HERE)}\n".encode())
    for _ in range(50):
        time.sleep(0.1)
        if (OUT / "screen-end.ppm").exists() and (OUT / "screen-end.ppm").stat().st_size >= W * H * 3:
            break
    time.sleep(0.3)
finally:
    qemu.kill()
    for p in (qemu, gdb):
        try:
            p.wait(timeout=3)
        except subprocess.TimeoutExpired:
            p.kill()

for rawf in sorted(OUT.glob("frame-*.raw")):   # XRGB, little endian: bytes b, g, r, x
    Image.frombytes("RGBX", (W, H), rawf.read_bytes(), "raw", "BGRX").convert("RGB").save(rawf.with_suffix(".png"))
    rawf.unlink()
Image.open(OUT / "screen-end.ppm").convert("RGB").save(OUT / "screen-end.png")
last, screens = None, 0
for t, shot in shots:   # keep a picture only when it differs from the one before
    try:
        im = Image.open(shot).convert("RGB")
    except (OSError, FileNotFoundError):   # cut off when QEMU stopped
        shot.unlink(missing_ok=True); continue
    shot.unlink()
    if im.tobytes() != last:
        screens += 1
        im.save(OUT / f"screen-{screens:03d}.png")
        events.append(["screen", t, f"screen-{screens:03d}.png"])
        last = im.tobytes()
events.sort(key=lambda e: e[1])
for f in ("frames.txt", "screen-end.ppm", "monitor.sock", "tampered.zimg", "crash.zimg"):
    (OUT / f).unlink(missing_ok=True)
gdb_script.unlink()
(OUT / "serial.log").write_bytes(raw)
meta = dict(command=cmd, events=events, frames=frames_seen, ended_at_seconds=end_at, recorded_seconds=time.monotonic() - start,
            qemu=subprocess.check_output(["qemu-system-riscv64", "--version"], text=True).splitlines()[0])
(OUT / "events.json").write_text(json.dumps(meta, indent=2) + "\n")
log = raw.decode(errors="replace")
if TAMPER:
    assert "halt: image rejected" in log and "LDR|" not in log, "the tampered image was not stopped"
    print(f"recorded: tampered image stopped, {frames_seen} frames")
elif CRASH:
    assert "faulting PD: inspector" in log and screens >= 2, "the inspector was not stopped by the kernel"
    print(f"recorded: inspector stopped, {frames_seen} loader frames, {screens} screens")
else:
    assert "CONTROL|INFO: running" in log and frames_seen >= 3, "the slice's loop did not start"
    print(f"recorded: loop running after {end_at:.2f} s, {frames_seen} frames" + (f", {screens} screens" if WATCH else ""))
