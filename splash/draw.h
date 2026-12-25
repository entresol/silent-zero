/* SPDX-License-Identifier: BSD-2-Clause */
/*
 * Drawing in four shades: rectangles, bevelled edges and grey-scale type, into a framebuffer of one byte per pixel
 * holding a shade 0..3 (black, dark grey, light grey, white). Shared by the boot splash (splash.c, in the loader) and
 * the inspector (../slice/src/inspector.c); each brings its own glyph tables (gen_glyphs.py). Freestanding: no libc,
 * no heap, no floating point. Everything is static, so each user compiles only what it calls.
 */
#pragma once
#include <stdint.h>

struct glyph { uint8_t ch, w, adv; int8_t left; uint16_t off; };
struct font { uint8_t height, count; uint16_t size; const struct glyph *g; const uint8_t *data; };
enum { BLACK, DARK, LIGHT, WHITE };

struct fb { uint8_t *px; int w, h; };

static void rect(struct fb *f, int x, int y, int w, int h, uint8_t c) {
    for (int j = y; j < y + h; j++)
        if (j >= 0 && j < f->h)
            for (int i = x; i < x + w; i++)
                if (i >= 0 && i < f->w) f->px[j * f->w + i] = c;
}

/* raised (out = 1) or sunken (out = 0) edge, two pixels deep */
static void bevel(struct fb *f, int x, int y, int w, int h, int out) {
    uint8_t hi = out ? WHITE : DARK, lo = out ? BLACK : WHITE;
    rect(f, x, y, w, 1, hi);         rect(f, x, y, 1, h, hi);
    rect(f, x, y + h - 1, w, 1, lo); rect(f, x + w - 1, y, 1, h, lo);
    if (out) { rect(f, x + 1, y + h - 2, w - 2, 1, DARK); rect(f, x + w - 2, y + 1, 1, h - 2, DARK); }
    else     { rect(f, x + 1, y + 1, w - 2, 1, BLACK);    rect(f, x + 1, y + 1, 1, h - 2, BLACK); }
}

static const struct glyph *find(const struct font *fo, uint8_t ch) {
    for (int i = 0; i < fo->count; i++)
        if (fo->g[i].ch == ch) return &fo->g[i];
    return 0;
}

/* blend a 2-bit coverage value over the pixel below, in the 4-shade space */
static void plot(struct fb *f, int x, int y, uint8_t a, uint8_t c) {
    if (!a || x < 0 || y < 0 || x >= f->w || y >= f->h) return;
    uint8_t *p = &f->px[y * f->w + x];
    *p = (uint8_t)((c * a + *p * (3 - a) + 1) / 3);
}

static int text_width(const struct font *fo, const char *s) {
    int w = 0;
    for (; *s; s++) { const struct glyph *g = find(fo, (uint8_t)*s); w += g ? g->adv : 4; }
    return w;
}

static void text(struct fb *f, const struct font *fo, int x, int y, const char *s, uint8_t c) {
    for (; *s; s++) {
        const struct glyph *g = find(fo, (uint8_t)*s);
        if (!g) { x += 4; continue; }
        const uint8_t *d = fo->data + g->off, *end = fo->data + (g + 1 < fo->g + fo->count ? g[1].off : fo->size);
        for (int n = 0; d < end; d++) {                   /* see gen_glyphs.py, encode() */
            uint8_t v = *d >> 6, skip = *d & 63;
            if (!v) { n += skip + 1; continue; }
            n += skip;
            plot(f, x + g->left + n % g->w, y + n / g->w, v, c);
            n++;
        }
        x += g->adv;
    }
}
