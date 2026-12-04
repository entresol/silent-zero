#!/bin/sh
# SPDX-License-Identifier: BSD-2-Clause
# Fetches what the slice is built with, at fixed versions, into deps/: the seL4 Microkit SDK, the xPack RISC-V GCC
# and the sDDF sources. Tarballs are checked against their SHA-256, the sources against their commit. Nothing is
# installed outside deps/ and nothing in deps/ is changed.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
deps="$here/deps"
mkdir -p "$deps"

case "$(uname -s)-$(uname -m)" in
Darwin-arm64)
	sdk=macos-aarch64 sdk_sha=37b710257ac1f6e2a511d8acb7adb4d0953e3b8ac2f4c5ab3b021f81b1ecc094
	gcc=darwin-arm64 gcc_sha=6588e8351455fad8aca37551f0e5a5543f3346bfa9a837cf03cbd3bdd4989f8f ;;
Linux-x86_64)
	sdk=linux-x86-64 sdk_sha=10bc305713965a01e52b6c7567cea4952b0cc4dde4befa2e6e72b8dce2715f6b
	gcc=linux-x64 gcc_sha=aaaa8060c914851a3e5ee1ba82cc3d6f80972f90638a05c6e823a37557a33758 ;;
*)
	echo "no pinned toolchain for $(uname -s)-$(uname -m)" >&2; exit 1 ;;
esac

# name, URL, SHA-256: downloads once, checks every time, unpacks into deps/<name>.
tarball() {
	file="$deps/$(basename "$2")"
	[ -f "$file" ] || curl -fsSL -o "$file" "$2"
	echo "$3  $file" | shasum -a 256 -c - >/dev/null || { echo "$1: checksum mismatch" >&2; exit 1; }
	if [ ! -d "$deps/$1" ]; then
		mkdir "$deps/$1.tmp"
		tar -xzf "$file" -C "$deps/$1.tmp" --strip-components 1
		mv "$deps/$1.tmp" "$deps/$1"
	fi
	echo "$1 $3"
}

# name, repository, commit
source_at() {
	dir="$deps/$1"
	[ -d "$dir/.git" ] || { git init -q "$dir"; git -C "$dir" remote add origin "$2"; }
	git -C "$dir" fetch -q --depth 1 origin "$3"
	git -C "$dir" checkout -q --detach FETCH_HEAD
	test "$(git -C "$dir" rev-parse HEAD)" = "$3" || { echo "$1: not at $3" >&2; exit 1; }
	test -z "$(git -C "$dir" status --porcelain)" || { echo "$1: has local changes" >&2; exit 1; }
	echo "$1 $3"
}

tarball microkit-sdk \
	"https://github.com/seL4/microkit/releases/download/2.4.0/microkit-sdk-2.4.0-$sdk.tar.gz" "$sdk_sha"
tarball riscv-gcc \
	"https://github.com/xpack-dev-tools/riscv-none-elf-gcc-xpack/releases/download/v15.2.0-1/xpack-riscv-none-elf-gcc-15.2.0-1-$gcc.tar.gz" \
	"$gcc_sha"
source_at sddf https://github.com/au-ts/sddf.git 2b658c263cbc5e4746baeca21443c73eaba8780a
