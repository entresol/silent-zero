# SPDX-License-Identifier: BSD-2-Clause
# Needs clang with the RISC-V target and ld.lld; QEMU (qemu-system-riscv64) only for `make test`.
CC      := clang --target=riscv64-unknown-elf -march=rv64imac_zifencei -mabi=lp64 -mcmodel=medany
CFLAGS  := -Os -ffreestanding -fno-builtin -fno-pic -fno-stack-protector -ffunction-sections -fdata-sections -Wall -Wextra -I. -I../splash
LD      := ld.lld --gc-sections -nostdlib

all: loader.elf kernel.zimg

sha256_tables.h: gen_sha_tables.py
	python3 -I gen_sha_tables.py

sha256.o: sha256.c sha256.h sha256_tables.h
	$(CC) $(CFLAGS) -c $< -o $@
loader.o: loader.c sha256.h
	$(CC) $(CFLAGS) -c $< -o $@
splash.o: ../splash/splash.c ../splash/glyphs.h
	$(CC) $(CFLAGS) -c $< -o $@
start.o: start.S
	$(CC) -c $< -o $@

loader.elf: start.o loader.o sha256.o splash.o loader.ld
	$(LD) -T loader.ld -o $@ start.o loader.o sha256.o splash.o

kernel_start.o: kernel_start.S
	$(CC) -c $< -o $@
kernel_stub.o: kernel_stub.c
	$(CC) $(CFLAGS) -c $< -o $@
kernel.elf: kernel_start.o kernel_stub.o kernel.ld
	$(LD) -T kernel.ld -o $@ kernel_start.o kernel_stub.o
kernel.bin: kernel.elf
	llvm-objcopy -O binary $< $@
kernel.zimg: kernel.bin mkimage.py
	python3 -I mkimage.py kernel.bin $@
# The HiFive Unleashed model, behind OpenSBI, starting seL4's ELF loader from sel4-demo/ (run its build.sh first).
# Built with the xPack RISC-V GCC that sel4-demo needs anyway.
HCC     := riscv-none-elf-gcc -march=rv64imac_zicsr_zifencei -mabi=lp64 -mcmodel=medany -DPLAT_HIFIVE
HLD     := riscv-none-elf-ld -m elf64lriscv --gc-sections -nostdlib
HOBJ    := hifive/start.o hifive/loader.o hifive/sha256.o hifive/splash.o
SEL4_ELFLOADER := sel4-demo/build/elfloader/elfloader

hifive: hifive/loader.elf hifive/sel4.zimg
hifive/%.o: %.c sha256.h sha256_tables.h | hifive-dir
	$(HCC) $(CFLAGS) -c $< -o $@
hifive/splash.o: ../splash/splash.c ../splash/glyphs.h | hifive-dir
	$(HCC) $(CFLAGS) -c $< -o $@
hifive/start.o: start.S | hifive-dir
	$(HCC) -c $< -o $@
hifive/loader.elf: $(HOBJ) loader-hifive.ld
	$(HLD) -T loader-hifive.ld -o $@ $(HOBJ)
hifive/sel4.zimg: $(SEL4_ELFLOADER) mkimage.py | hifive-dir
	riscv-none-elf-objcopy -O binary $< hifive/sel4.bin
	python3 -I mkimage.py hifive/sel4.bin $@
hifive-dir:
	@mkdir -p hifive
# QEMU "virt" behind OpenSBI, in front of the slice's seL4 Microkit system: build ../slice first (make there).
# The Microkit image is a U-Boot image whose 64-byte header is dropped; its payload starts with a 64-byte Linux image
# header, so the entry is 128 bytes into the zOS image.
XPACK   ?= ../slice/deps/riscv-gcc/bin/riscv-none-elf-
VCC     := $(XPACK)gcc -march=rv64imac_zicsr_zifencei -mabi=lp64 -mcmodel=medany -DPLAT_VIRT_SBI
VOBJ    := chain/start.o chain/loader.o chain/sha256.o chain/splash.o
SLICE_IMG := ../slice/build/loader.img

chain: chain/loader.elf chain/slice.zimg
chain/%.o: %.c sha256.h sha256_tables.h | chain-dir
	$(VCC) $(CFLAGS) -c $< -o $@
chain/splash.o: ../splash/splash.c ../splash/glyphs.h | chain-dir
	$(VCC) $(CFLAGS) -c $< -o $@
chain/start.o: start.S | chain-dir
	$(VCC) -c $< -o $@
chain/loader.elf: $(VOBJ) loader-hifive.ld
	$(VCC) -nostdlib -Wl,--gc-sections -T loader-hifive.ld -o $@ $(VOBJ) -lgcc   # GCC calls libgcc to swap bytes
chain/slice.zimg: $(SLICE_IMG) mkimage.py | chain-dir
	tail -c +65 $< > chain/slice.bin
	python3 -I mkimage.py chain/slice.bin $@ 128
chain-dir:
	@mkdir -p chain
# OpenSBI (QEMU's default firmware) starts the loader at 0x80200000; the image goes 128 bytes below 0x90000000.
run-chain: chain
	qemu-system-riscv64 -machine virt -m 2G -serial mon:stdio -device ramfb -kernel chain/loader.elf \
		-device loader,file=chain/slice.zimg,addr=0x8fffff80,force-raw=on
# The six cases of `make test`, on the chain: the good image must reach the slice's control loop.
test-chain: chain
	python3 -I test.py --chain
# The chain recorded, good and tampered (asserts on the outcome), and the video of both runs; ../assets/video holds a copy.
record-chain: chain
	python3 -I record_chain.py && python3 -I record_chain.py --tamper
video-chain:
	python3 -I render_chain.py
# The inspector taking over the display, and stopped by the kernel at a forbidden write (scenario 9 of the slice's tests);
# needs the slice's debug build. ../assets/video/slice-inspector.mp4 holds a copy.
record-inspector: chain
	python3 -I record_chain.py --inspector && python3 -I record_chain.py --inspector-crash
video-inspector:
	python3 -I render_chain.py --inspector
# Boots the good and a tampered image and records both (asserts on the outcome); then the video of both runs.
test-hifive: hifive
	python3 -I record_hifive.py && python3 -I record_hifive.py --tamper
video-hifive:
	python3 -I render_hifive.py

test: all
	python3 -I test.py

test-sha:
	cc -O2 -Wall -Wextra -I. test_sha.c sha256.c -o test_sha && python3 -I test_sha.py

clean:
	rm -f *.o *.elf *.bin *.zimg *.ppm *.log *.sock test_sha sha256_tables.h bad-*.png
	rm -rf hifive chain
