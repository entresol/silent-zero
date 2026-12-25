/*
 * SPDX-License-Identifier: BSD-2-Clause
 *
 * The inspector: shows on the display what the system is and what it does, live. It takes over the ram framebuffer
 * the zOS loader drew its boot screen into, and draws one window: the protection domains as the system description
 * declares them (build/system.h, from slice.system), and what the loop, the broker and the plant are doing now.
 *
 * It only reads. Every slot and record it shows is mapped read-only; it writes to nothing but its own display. It
 * runs at the lowest priority with its own budget, so whatever it does, it cannot delay the loop: the kernel's
 * scheduler sees to that, not the inspector. Without a display (no ramfb device) it draws nothing and stops.
 *
 * Drawing goes into a canvas of one shade per pixel (../../splash/draw.h, shared with the boot screen); only the parts
 * that change are copied to the framebuffer after the first picture.
 */
#include <stdbool.h>
#include <stdint.h>
#include <microkit.h>
#include "slice.h"
#include "draw.h"
#include "inspector_glyphs.h"
#include "system.h"

#define W 1120
#define H 832
#define FB_BYTES (W * H * 4) /* the ramfb request lives in the page after the picture */
#define REFRESH_TICKS (TICKS_PER_MS * 250)

uintptr_t fw_cfg_base, fb_base, fb_paddr, canvas_base;

/*
 * For the harness, which reads it from the guest's memory: how many pictures the inspector has drawn, in the page after
 * the picture, at a physical address fixed in slice.system. Scenario 9 sets misbehave: after its third picture the
 * inspector writes to the lease slot, which it may only read, and must fault there.
 */
struct status { uint64_t pictures, attempted, survived; };
uint64_t misbehave __attribute__((section(".data")));
uintptr_t lease_slot, command_slot, actuation_slot, state_slot, trace_base, ledger_base;

/* ---- fw_cfg and the ram framebuffer, as in ../../loader/loader.c ---- */
static void fw_select(uint16_t sel) { *(volatile uint16_t *)(fw_cfg_base + 8) = __builtin_bswap16(sel); }
static uint8_t fw_byte(void) { return *(volatile uint8_t *)fw_cfg_base; }
static uint32_t fw_be32(void) { uint32_t v = 0; for (int i = 0; i < 4; i++) v = v << 8 | fw_byte(); return v; }

static bool fw_find(const char *name, uint16_t *sel)
{
    fw_select(0x19); /* the file directory */
    for (uint32_t count = fw_be32(); count; count--) {
        fw_be32();
        uint16_t s = (uint16_t)(fw_byte() << 8);
        s |= fw_byte();
        fw_byte(); fw_byte();
        bool same = true, end = false;
        for (int i = 0; i < 56; i++) { /* always consume the whole name field */
            uint8_t c = fw_byte();
            if (end) continue;
            if (c != (uint8_t)name[i]) same = false;
            if (!c) end = true;
        }
        if (same) { *sel = s; return true; }
    }
    return false;
}

struct fwdma { uint32_t control, length; uint64_t address; };
struct ramfb { uint64_t addr; uint32_t fourcc, flags, width, height, stride; } __attribute__((packed));

/*
 * Points the display at this framebuffer. The device reads request and configuration by physical address: both sit in
 * the page after the picture.
 */
static bool display_take(uint16_t sel)
{
    volatile struct fwdma *d = (volatile struct fwdma *)(fb_base + FB_BYTES);
    struct ramfb *c = (struct ramfb *)(fb_base + FB_BYTES + 64);
    c->addr = __builtin_bswap64(fb_paddr);
    c->fourcc = __builtin_bswap32(0x34325258); /* 'XR24' */
    c->flags = 0;
    c->width = __builtin_bswap32(W); c->height = __builtin_bswap32(H); c->stride = __builtin_bswap32(W * 4);
    d->control = __builtin_bswap32((uint32_t)sel << 16 | 0x08 | 0x10); /* select + write */
    d->length = __builtin_bswap32(sizeof *c);
    d->address = __builtin_bswap64(fb_paddr + FB_BYTES + 64);
    __atomic_thread_fence(__ATOMIC_SEQ_CST);
    *(volatile uint64_t *)(fw_cfg_base + 16) = __builtin_bswap64(fb_paddr + FB_BYTES);
    while (__builtin_bswap32(d->control) & ~1U) {}
    return !(__builtin_bswap32(d->control) & 1);
}

static struct fb canvas;

/* copy a rectangle of the canvas to the display, shades to pixels */
static void present(int x, int y, int w, int h)
{
    static const uint32_t pal[4] = { 0x000000, 0x555555, 0xAAAAAA, 0xFFFFFF };
    volatile uint32_t *d = (volatile uint32_t *)fb_base;
    for (int j = y; j < y + h; j++)
        for (int i = x; i < x + w; i++) d[j * W + i] = pal[canvas.px[j * W + i] & 3];
}

/* ---- numbers as text, without libc ---- */
static char *put(char *p, const char *s) { while (*s) *p++ = *s++; *p = 0; return p; }

static char *num(char *p, int64_t v)
{
    char t[20];
    int n = 0;
    uint64_t u = v < 0 ? -(uint64_t)v : (uint64_t)v;
    if (v < 0) *p++ = '-';
    do t[n++] = (char)('0' + u % 10); while (u /= 10);
    while (n) *p++ = t[--n];
    *p = 0;
    return p;
}

/* ---- layout ---- */
enum {
    ROW = 22, NOW_ROWS = 9,
    WW = 1000, WH = 640, WX = (W - WW) / 2, WY = (H - WH) / 2, /* the window */
    LX = WX + 24, LW = WW - 48, TY = WY + 134,                /* protection domains, the whole width */
    NY = TY + (NPDS + 1) * ROW + 14 + 70,                     /* below: now, and the joint */
    RX = LX, RW = 300,
    BX = LX + RW + 24, BW = LW - RW - 24, BY = NY, BH = 30,
};

static void label(int x, int y, const char *s) { text(&canvas, &font_semibold, x, y, s, BLACK); }

static void right(int x, int y, const char *s, uint8_t c) { text(&canvas, &font_semibold, x - text_width(&font_semibold, s), y, s, c); }

static void frame(void)
{
    struct fb *f = &canvas;
    rect(f, 0, 0, W, H, DARK);
    rect(f, WX + 4, WY + 4, WW, WH, BLACK);
    rect(f, WX, WY, WW, WH, LIGHT);
    bevel(f, WX, WY, WW, WH, 1);
    rect(f, WX + 2, WY + 2, WW - 4, 22, BLACK);
    const char *title = "zOS \xb7 inspector";
    text(f, &font_semibold, WX + (WW - text_width(&font_semibold, title)) / 2, WY + 5, title, WHITE);
    text(f, &font_thin, WX + 26, WY + 40, "silent zero OS", BLACK);
    const char *a = "seL4 MCS \xb7 Microkit 2.4.0 \xb7 QEMU virt", *b = "not the verified configuration";
    text(f, &font_regular, WX + WW - 28 - text_width(&font_regular, a), WY + 48, a, DARK);
    text(f, &font_regular, WX + WW - 28 - text_width(&font_regular, b), WY + 68, b, DARK);

    label(LX, TY - 24, "protection domains, as the system description declares them");
    int lh = (NPDS + 1) * ROW + 14;
    rect(f, LX, TY, LW, lh, WHITE);
    bevel(f, LX, TY, LW, lh, 0);
    static const int col[] = { 14, 124, 184, 294, 584 };
    static const char *const head[] = { "domain", "prio", "budget", "writes", "reads" };
    for (int i = 0; i < 5; i++) text(f, &font_semibold, LX + col[i], TY + 8, head[i], DARK);
    for (int r = 0; r < NPDS; r++) {
        int y = TY + 8 + (r + 1) * ROW;
        char prio[8];
        num(prio, pds[r].priority);
        const char *cell[] = { pds[r].name, prio, pds[r].time, pds[r].writes, pds[r].reads };
        for (int i = 0; i < 5; i++) text(f, i ? &font_regular : &font_semibold, LX + col[i], y, cell[i], BLACK);
    }
    text(f, &font_regular, LX, TY + lh + 10,
         "each region has one writer. the kernel enforces every line of this table; nothing else can.", DARK);

    label(RX, NY - 24, "now");
    text(f, &font_regular, BX, BY + BH + 8, "-1000", DARK);
    text(f, &font_regular, BX + BW / 2 - 3, BY + BH + 8, "0", DARK);
    right(BX + BW, BY + BH + 8, "1000 mrad", DARK);
    label(BX, BY - 24, "the joint");
    static const char *const legend[] = {
        "dark: the envelope, fixed when the system is built", "white: the lease the broker granted, while it lasts",
        "black: where the joint is   light: what the agent asks for" };
    for (int i = 0; i < 3; i++) text(f, &font_regular, BX, BY + BH + 104 + i * 18, legend[i], DARK);
    const char *foot = "the agent proposes. the loop disposes.";
    text(f, &font_regular, WX + WW - 28 - text_width(&font_regular, foot), WY + WH - 30, foot, DARK);
}

/* what the records say so far: counted incrementally, each entry once */
static uint64_t trace_seen, ledger_seen, moves, holds, grants, revokes, faults;

static void count(void)
{
    const volatile struct trace *t = (const volatile struct trace *)trace_base;
    const volatile struct ledger *l = (const volatile struct ledger *)ledger_base;
    uint64_t n = t->header.count;
    __atomic_thread_fence(__ATOMIC_SEQ_CST);
    if (n - trace_seen > TRACE_CAPACITY) trace_seen = n - TRACE_CAPACITY; /* fell behind the ring */
    for (; trace_seen < n; trace_seen++)
        if (t->entries[trace_seen % TRACE_CAPACITY].actuation.kind == MOVE) moves++; else holds++;
    n = l->header.count;
    __atomic_thread_fence(__ATOMIC_SEQ_CST);
    if (n - ledger_seen > LEDGER_CAPACITY) ledger_seen = n - LEDGER_CAPACITY;
    for (; ledger_seen < n; ledger_seen++) {
        uint64_t e = l->entries[ledger_seen % LEDGER_CAPACITY].event;
        grants += e == GRANT; revokes += e == REVOKE; faults += e == FAULT;
    }
}

static int bar_x(int64_t v) { return BX + 2 + (int)((v - ENV_MIN) * (BW - 5) / (ENV_MAX - ENV_MIN)); }

static void now(uint64_t frames)
{
    struct fb *f = &canvas;
    static struct lease l; /* the last consistent copy of each slot; a torn read keeps it */
    static struct command c;
    static struct actuation a;
    static struct state s;
    uint64_t seq, t = rdtime();
    bool hl = slot_read((volatile uint64_t *)lease_slot, &l, SLOT_WORDS(l), &seq);
    bool hc = slot_read((volatile uint64_t *)command_slot, &c, SLOT_WORDS(c), &seq);
    bool ha = slot_read((volatile uint64_t *)actuation_slot, &a, SLOT_WORDS(a), &seq);
    bool hs = slot_read((volatile uint64_t *)state_slot, &s, SLOT_WORDS(s), &seq);
    count();

    int rh = NOW_ROWS * ROW + 14;
    rect(f, RX, NY, RW, rh, WHITE);
    bevel(f, RX, NY, RW, rh, 0);
    char v[NOW_ROWS][40];
    char *p;
    num(v[0], (int64_t)a.period);
    put(v[1], !ha ? "-" : a.kind == MOVE ? "MOVE" : "HOLD");
    num(v[2], hc ? c.setpoint : 0);
    p = num(v[3], (int64_t)(a.late / 1000)); put(p, " us");
    p = num(v[4], (int64_t)l.id); if (!hl || !l.id) put(v[4], "none");
    p = num(v[5], l.min); p = put(p, " .. "); num(p, l.max);
    p = num(v[6], l.end > t ? (int64_t)((l.end - t) / TICKS_PER_MS) : 0); put(p, " ms");
    num(v[7], hs ? s.position : 0);
    num(v[8], hs ? s.velocity : 0);
    static const char *const key[NOW_ROWS] = { "loop period", "decision", "setpoint asked", "late", "lease",
                                               "lease range", "lease ends in", "position", "speed per period" };
    for (int r = 0; r < NOW_ROWS; r++) {
        int y = NY + 8 + r * ROW;
        text(f, &font_regular, RX + 14, y, key[r], DARK);
        right(RX + RW - 14, y, v[r], BLACK);
    }

    /* the bar: the fixed envelope is the whole track, the lease a lighter window, the position a black mark */
    rect(f, BX, BY - 4, BW, BH + 8, LIGHT);
    rect(f, BX, BY, BW, BH, DARK);
    bevel(f, BX, BY, BW, BH, 0);
    if (hl && l.id && l.end > t) {
        int x0 = bar_x(l.min < ENV_MIN ? ENV_MIN : l.min), x1 = bar_x(l.max > ENV_MAX ? ENV_MAX : l.max);
        rect(f, x0, BY + 2, x1 - x0 + 1, BH - 4, WHITE);
    }
    if (hc) rect(f, bar_x(c.setpoint < ENV_MIN ? ENV_MIN : c.setpoint > ENV_MAX ? ENV_MAX : c.setpoint), BY + 2, 1, BH - 4, LIGHT);
    if (hs) rect(f, bar_x(s.position) - 1, BY - 4, 3, BH + 8, BLACK);

    int cy = BY + BH + 40;
    rect(f, BX, cy, BW, 2 * ROW, LIGHT);
    char line[160];
    p = put(line, "periods ");    p = num(p, (int64_t)(moves + holds));
    p = put(p, "    passed ");   p = num(p, (int64_t)moves);
    p = put(p, "    held ");     p = num(p, (int64_t)holds);
    p = put(p, "    leases granted "); p = num(p, (int64_t)grants);
    p = put(p, "    revoked ");  p = num(p, (int64_t)revokes);
    p = put(p, "    agent faults "); num(p, (int64_t)faults);
    text(f, &font_regular, BX, cy, line, BLACK);
    p = put(line, "the inspector: read-only, priority 1, its own budget. picture ");
    p = num(p, (int64_t)frames); p = put(p, ", up "); p = num(p, (int64_t)(t / (TICKS_PER_MS * 1000))); put(p, " s");
    text(f, &font_regular, BX, cy + ROW, line, DARK);

    present(RX, NY, RW, rh);
    present(BX, BY - 4, BW, BH + 8);
    present(BX, cy, BW, 2 * ROW);
}

void init(void)
{
    volatile struct status *st = (volatile struct status *)(fb_base + FB_BYTES + 128);
    uint16_t sel;
    canvas = (struct fb){ (uint8_t *)canvas_base, W, H };
    if (!fw_find("etc/ramfb", &sel)) return; /* no display: nothing to show */
    /* The whole first picture before the display switches over: until then it keeps the loader's screen, so no
     * black or half-drawn frame comes between the two. */
    frame();
    now(1);
    present(0, 0, W, H);
    if (!display_take(sel)) return;
    st->pictures = 1;
    for (uint64_t frames = 2;; frames++) {
        uint64_t next = rdtime() + REFRESH_TICKS;
        while (rdtime() < next) seL4_Yield(); /* gives the rest of its budget back */
        now(frames);
        st->pictures = frames;
        if (misbehave && frames == 3) {
            st->attempted = 1;
            *(volatile uint64_t *)lease_slot = 0; /* mapped read-only: the kernel stops the inspector here */
            st->survived = 1;
        }
    }
}

void notified(microkit_channel ch) {}
