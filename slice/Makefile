# SPDX-License-Identifier: BSD-2-Clause
#
# make          builds build/loader.img in the debug configuration, whose kernel prints to the console
# make run      boots it in QEMU
# make test     runs every scenario and every ablation (test/harness.py) on the release kernel, which has no
#               console and no debug system calls; the harness reads its evidence from the guest's memory
#
# The toolchain comes from fetch.sh into deps/.

SDK := deps/microkit-sdk
BOARD := qemu_virt_riscv64
CONFIG ?= debug
BUILD := build
BOARD_DIR := $(SDK)/board/$(BOARD)/$(CONFIG)
CROSS := deps/riscv-gcc/bin/riscv-none-elf-

CC := $(CROSS)gcc
LD := $(CROSS)ld
CFLAGS := -nostdlib -ffreestanding -g -O2 -Wall -Wextra -Wno-unused-parameter -Werror -march=rv64imafdc_zicsr_zifencei -mabi=lp64d \
	-Iinclude -I$(BOARD_DIR)/include -I$(BUILD) -I../splash
# Entry points have fixed signatures, hence -Wno-unused-parameter. The xPack linker defaults to 32-bit RISC-V.
LDFLAGS := -m elf64lriscv -L$(BOARD_DIR)/lib
LIBS := -lmicrokit -Tmicrokit.ld

PDS := control broker agent plant inspector
ELFS := $(PDS:%=$(BUILD)/%.elf)

all: $(BUILD)/loader.img

$(BUILD)/%.o: src/%.c include/*.h Makefile | $(BUILD)
	$(CC) -c $(CFLAGS) $< -o $@

# The inspector shows the protection domains as slice.system declares them.
$(BUILD)/inspector.o: $(BUILD)/system.h ../splash/draw.h
# Drawing is not on any deadline: the inspector is built for size.
$(BUILD)/inspector.o: CFLAGS += -Os
$(BUILD)/system.h: slice.system gen_system.py | $(BUILD)
	python3 -I gen_system.py $< $@

# Linked through GCC, which finds libgcc for the byte swaps that talking to fw_cfg needs.
$(BUILD)/inspector.elf: $(BUILD)/inspector.o
	$(CC) $(CFLAGS) -L$(BOARD_DIR)/lib $< $(LIBS) -lgcc -o $@

$(BUILD)/%.elf: $(BUILD)/%.o
	$(LD) $(LDFLAGS) $< $(LIBS) -o $@

$(BUILD)/loader.img: $(ELFS) slice.system
	$(SDK)/bin/microkit slice.system --search-path $(BUILD) --board $(BOARD) --config $(CONFIG) \
		-o $@ -r $(BUILD)/report.txt

$(BUILD):
	mkdir -p $@

run: $(BUILD)/loader.img
	qemu-system-riscv64 -machine virt -nographic -serial mon:stdio -m size=2G -kernel $<

test:
	python3 -I test/harness.py

# Every part of the system in bytes, release configuration, written to ../SIZES.md. Every byte has to earn its place.
sizes:
	python3 -I sizes.py

clean:
	rm -rf $(BUILD)

.PHONY: all run test sizes clean
.SECONDARY:
.DELETE_ON_ERROR:
