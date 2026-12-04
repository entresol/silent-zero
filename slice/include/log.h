/*
 * SPDX-License-Identifier: BSD-2-Clause
 *
 * Decimal numbers on the debug console. libmicrokit prints only strings and hex; the harness reads decimals. A
 * release build of the kernel prints nothing.
 */
#pragma once

#include <stdint.h>
#include <microkit.h>

static inline void log_u(uint64_t v)
{
    char buf[20];
    int n = 0;

    do {
        buf[n++] = '0' + v % 10;
        v /= 10;
    } while (v);
    while (n) microkit_dbg_putc(buf[--n]);
}

static inline void log_i(int64_t v)
{
    if (v < 0) {
        microkit_dbg_putc('-');
        log_u(-(uint64_t)v);
    } else {
        log_u(v);
    }
}

/* " key=value" */
static inline void log_kv(const char *key, uint64_t v)
{
    microkit_dbg_putc(' ');
    microkit_dbg_puts(key);
    microkit_dbg_putc('=');
    log_u(v);
}

static inline void log_kvi(const char *key, int64_t v)
{
    microkit_dbg_putc(' ');
    microkit_dbg_puts(key);
    microkit_dbg_putc('=');
    log_i(v);
}
