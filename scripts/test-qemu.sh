#!/bin/sh
# Boot the ISO in QEMU (UEFI). Usage: ./scripts/test-qemu.sh <iso>
set -e
ISO="${1:?usage: test-qemu.sh <iso>}"
qemu-system-x86_64 -m 2048 -smp 2 -enable-kvm \
  -bios /usr/share/OVMF/OVMF_CODE_4M.fd \
  -cdrom "$ISO" -boot d
