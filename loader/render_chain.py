#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Renders the two recordings of record_chain.py as one video: the slice's image, then the same image tampered with.

The layout of render_hifive.py: left the unedited serial console, right the loader's screen, both at the time they were
recorded. The screen is the framebuffer the loader drew into, copied out of guest memory each time it finished a frame;
QEMU pauses while a frame is copied, and the pauses are included in the timing. At the end of each run the recorder took
the display once more, and it still held the loader's last picture. Nothing is added to or removed from the console
output. Uses the macOS system fonts Menlo and SF; writes recording-chain/loader-slice-boot.mp4.

With --inspector it renders the two recordings of record_chain.py --inspector and --inspector-crash instead: the
inspector taking over the display and showing the running system, then the inspector stopped by the kernel at its
forbidden write. The screen is shown whole, scaled to 15/16: the loader's pictures from guest memory as above, then
the display as QEMU's monitor took it, four times a second. The console's colour codes (the kernel prints one warning in
colour) are left out; its text is unedited. Writes recording-inspector/inspector.mp4."""
from bisect import bisect_right
import json, math, re, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
W, H, FPS = 1920, 1080, 25
BG, PANEL, LINE, TEXT, DIM, OK, STOP = '#1c1e1f', '#26292b', '#3a3e41', '#eceeef', '#9aa1a6', '#7ad3a6', '#f08a7e'
ACCENT = '#fe9f04'
mono = ImageFont.truetype('/System/Library/Fonts/Menlo.ttc', 14)
small = ImageFont.truetype('/System/Library/Fonts/SFNS.ttf', 17)
ui = ImageFont.truetype('/System/Library/Fonts/SFNS.ttf', 22)
big = ImageFont.truetype('/System/Library/Fonts/SFNS.ttf', 40)

SX, SY, SW, SH = 836, 128, 1050, 780                   # the loader's panel, enlarged 1.5 times
PANEL_BOX = (210, 157, 910, 677)                       # 700 x 520 of the 1120 x 832 screen around the 560 x 404 panel
CX, CY, CW, CH = 32, 128, 780, 782                     # console
PHASES = [  # name, what, serial line that starts it
    ('Firmware', 'OpenSBI v1.8.1', 'OpenSBI'),
    ('zOS loader', 'checks the image', 'zOS loader'),
    ('Microkit loader', 'unpacks kernel and system', 'loader for seL4 starting'),
    ('seL4 kernel', 'MCS, not the verified configuration', 'Bootstrapping kernel'),
    ('The slice', 'four protection domains', 'Microkit Monitor started'),
]
INSPECTOR = '--inspector' in sys.argv
if INSPECTOR:   # the inspector's phase starts with its first picture on the display, not with a line on the console
    PHASES[4] = ('The slice', 'five protection domains', 'Microkit Monitor started')
    PHASES.append(('Inspector', 'shows the system, reads only', None))


def load(name):
    rec = json.loads((HERE / name / 'events.json').read_text())
    serial = [(t, s.replace('\r', '')) for kind, t, s in rec['events'] if kind == 'serial']
    text, prefixes = '', []
    for _, s in serial:   # colour codes may be split between two pieces: left out of the whole text, also a cut-off one
        text += s
        prefixes.append(re.sub(r'\x1b(\[[0-9;]*m|\[?[0-9;]*$)', '', text))
    shown = [(kind, t, Image.open(HERE / name / f).convert('RGB')) for kind, t, f in rec['events'] if kind in ('frame', 'screen')]
    pictures = [(t, im) for _, t, im in shown]
    loader_last = [im for kind, _, im in shown if kind == 'frame'][-1].tobytes()
    # the inspector's phase: the first picture QEMU's monitor took that is no longer the loader's last
    inspector_at = next((t for kind, t, im in shown if kind == 'screen' and im.tobytes() != loader_last), math.inf)
    fit = (lambda im: im.resize((SW, SH), Image.LANCZOS)) if INSPECTOR else (lambda im: im.crop(PANEL_BOX).resize((SW, SH), Image.LANCZOS))
    frames = [(t, fit(im)) for t, im in pictures]
    fault = next((t for t, s in serial if 'faulting PD' in s), None)
    return dict(times=[t for t, _ in serial], prefixes=prefixes, frames=frames, end=rec['ended_at_seconds'],
                recorded=rec['recorded_seconds'], inspector_at=inspector_at, fault=fault)


def draw(run, t, title, note):
    clock = min(t, run['recorded'])
    im = Image.new('RGB', (W, H), BG)
    d = ImageDraw.Draw(im)
    d.rectangle((32, 36, 37, 92), fill=ACCENT)
    d.text((56, 30), title, font=big, fill=TEXT)
    d.text((58, 80), note, font=small, fill=DIM)

    i = bisect_right(run['times'], clock) - 1
    text = run['prefixes'][i] if i >= 0 else ''
    d.rectangle((CX, CY, CX + CW, CY + CH), fill=PANEL, outline=LINE)
    d.text((CX + 16, CY - 26), 'Serial console, unedited QEMU output', font=small, fill=DIM)
    lines = text.split('\n')[-(CH - 24) // 18:]
    for n, line in enumerate(lines):
        colour = STOP if line.startswith(('halt:', 'MON|ERROR')) else \
                 OK if line.startswith(('MON|', 'AGENT|', 'BROKER|', 'CONTROL|', 'PLANT|')) else TEXT if line.startswith(('zOS', 'display', 'header', 'sha256', 'jump')) else DIM
        d.text((CX + 14, CY + 12 + n * 18), line[:90], font=mono, fill=colour)

    j = bisect_right([t for t, _ in run['frames']], clock) - 1
    d.text((SX, CY - 26), 'Display: the loader\'s pictures from guest memory, then the screen through QEMU\'s monitor (scaled)'
           if INSPECTOR else 'Loader screen, copied from guest memory (panel enlarged)', font=small, fill=DIM)
    if j >= 0:
        im.paste(run['frames'][j][1], (SX, SY))
    else:
        d.rectangle((SX, SY, SX + SW, SY + SH), fill='#000000', outline=LINE)
        d.text((SX + SW // 2, SY + SH // 2), 'No frame yet: the firmware is still running', font=ui, fill=DIM, anchor='mm')

    halted = 'halt: image rejected' in text
    stopped = 'faulting PD: inspector' in text
    reached = [p[2] in text if p[2] else clock >= run['inspector_at'] for p in PHASES]
    x0, pw = 32, (W - 64) // len(PHASES)
    for k, (name, what, _) in enumerate(PHASES):
        x = x0 + k * pw
        current = reached[k] and not any(reached[k + 1:])
        stop_here = (halted and k == 1) or (stopped and k == 5)
        state = (STOP if stop_here else OK if reached[k] and not current else ACCENT if current else LINE)
        d.rectangle((x, 940, x + pw - 12, 944), fill=state)
        d.text((x, 956), name, font=ui, fill=TEXT if reached[k] else DIM)
        sub = ('stopped: hash mismatch' if halted and k == 1 else 'not started' if halted and k > 1 else
               'stopped by the kernel' if stopped and k == 5 else what)
        d.text((x, 988), sub, font=small, fill=STOP if (halted and k >= 1) or stop_here else DIM)
    d.text((32, 1040), f'time since QEMU started: {clock:5.2f} s   ·   QEMU virt with OpenSBI   ·   '
           'QEMU pauses while each frame is copied; the pauses are included in the timing', font=small, fill=DIM)
    return im


def card(line1, line2, line3=''):
    im = Image.new('RGB', (W, H), BG)
    d = ImageDraw.Draw(im)
    d.rectangle((W // 2 - 420, H // 2 - 62, W // 2 - 415, H // 2 + (88 if line3 else 50)), fill=ACCENT)
    d.text((W // 2 - 392, H // 2 - 64), line1, font=big, fill=TEXT)
    d.text((W // 2 - 390, H // 2 + 6), line2, font=ui, fill=DIM)
    d.text((W // 2 - 390, H // 2 + 46), line3, font=small, fill=DIM)
    return im


if INSPECTOR:
    good, crash = load('recording-inspector'), load('recording-inspector-crash')
    scenes = [
        (3.0, lambda t: card('A window onto the running system', 'the zOS loader starts the slice; the inspector takes over the display',
                             'Simulated in QEMU\'s virt machine with seL4 Microkit 2.4.0 (MCS); not seL4\'s verified configuration.'), None),
        (good['recorded'], lambda t: draw(good, t, 'The inspector shows the running system',
                                          'what the system description declares, and what the loop, the broker and the joint do now; '
                                          'priority 1, 1 ms per 50 ms, reads only'), 'still-inspector.png'),
        (3.5, lambda t: card('The inspector misbehaves', 'after its third picture it writes to the lease slot, which it may only read',
                             'Scenario 9 of the slice\'s tests, booted with the debug kernel so that the console shows the fault.'), None),
        (crash['fault'] + 6.0, lambda t: draw(crash, t, 'The kernel stops it',
                                              'its picture freezes at the third; the monitor reports the fault; the broker goes on granting leases'),
         'still-inspector-stopped.png'),
        (4.0, lambda t: card('The loop never noticed', 'the tests read the plant\'s own record: every period decided, the invariant held',
                             'slice/test/harness.py, scenario 9; all nine scenarios and six ablations pass while the inspector draws.'), None),
    ]
    STILLS, out = HERE / 'recording-inspector', HERE / 'recording-inspector' / 'inspector.mp4'
else:
    good, bad = load('recording-chain'), load('recording-chain-tampered')
    STILLS = HERE / 'recording-chain'
    scenes = [  # seconds, frame for a time within the scene, name of the still taken from its last frame
        (3.0, lambda t: card('Power-on to the first slice', 'OpenSBI, the zOS loader, seL4 Microkit 2.4.0 (MCS), four protection domains',
                             'Simulated in QEMU\'s virt machine, which has a display; not seL4\'s verified configuration.'), None),
        (good['end'] + 4.0, lambda t: draw(good, t, 'The image checks out, the loop runs',
                                           'the loader hashes the image, shows the result and only then starts it; '
                                           'an agent asks the broker for a lease, the control loop runs every 10 ms'), 'still-good.png'),
        (3.0, lambda t: card('The same image, tampered with', 'one bit flipped after the image was built and hashed',
                             'A hash stored with the image catches this, not an attacker who rewrites the hash too; signing the image comes next.'), None),
        (bad['end'] + 5.0, lambda t: draw(bad, t, 'Tampered image',
                                          'the hash no longer matches: the loader says so on screen and does not start the system'), 'still-tampered.png'),
    ]
    out = HERE / 'recording-chain' / 'loader-slice-boot.mp4'
enc = subprocess.Popen(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pixel_format', 'rgb24',
                        '-video_size', f'{W}x{H}', '-framerate', str(FPS), '-i', '-', '-an', '-c:v', 'libx264',
                        '-preset', 'slow', '-crf', '24', '-tune', 'stillimage', '-pix_fmt', 'yuv420p',
                        '-movflags', '+faststart', str(out)], stdin=subprocess.PIPE)
total = 0.0
for seconds, frame, still in scenes:
    for n in range(math.ceil(seconds * FPS)):
        im = frame(n / FPS)
        enc.stdin.write(im.tobytes())
    total += seconds
    if still:
        im.save(STILLS / still)
enc.stdin.close()
assert enc.wait() == 0
print(f'rendered {out.name}: {total:.1f} s, {out.stat().st_size / 1024:.0f} KiB')
