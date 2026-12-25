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
	-Iinclude -I$(BOARD_DIR)/include
# Entry points have fixed signatures, hence -Wno-unused-parameter. The xPack linker defaults to 32-bit RISC-V.
LDFLAGS := -m elf64lriscv -L$(BOARD_DIR)/lib
LIBS := -lmicrokit -Tmicrokit.ld

PDS := control broker agent plant
ELFS := $(PDS:%=$(BUILD)/%.elf)

all: $(BUILD)/loader.img

$(BUILD)/%.o: src/%.c include/*.h Makefile | $(BUILD)
	$(CC) -c $(CFLAGS) $< -o $@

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

# Every part of the image, in bytes: our protection domains, then what Microkit brings (kernel, initialiser, monitor,
# its loader), then the whole image. Every byte has to earn its place; README.md, "Sizes", keeps the last count.
sizes: $(BUILD)/loader.img
	@$(CROSS)size $(ELFS) $(BOARD_DIR)/elf/sel4.elf $(BOARD_DIR)/elf/initialiser.elf $(BOARD_DIR)/elf/monitor.elf \
		$(BOARD_DIR)/elf/loader.elf | sed 's|$(BOARD_DIR)/elf/|microkit/|'
	@wc -c < $(BUILD)/loader.img | sed 's/^ */image (loader.img): /; s/$$/ bytes/'

clean:
	rm -rf $(BUILD)

.PHONY: all run test sizes clean
.SECONDARY:
.DELETE_ON_ERROR:
