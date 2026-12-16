#!/usr/bin/env bash
# Build and install the CH341 USB-serial driver for the running kernel.
# NVIDIA's Jetson kernel does not include it. Run again after a kernel update.
set -euo pipefail

kernel=$(uname -r)
version=${kernel%%-*}
headers=/lib/modules/$kernel/build

if modinfo ch341 >/dev/null 2>&1; then
  echo "ch341 is already available for $kernel"
  exit 0
fi
if [ ! -d "$headers" ]; then
  echo "Kernel headers not found at $headers" >&2
  exit 1
fi

build=$(mktemp -d)
trap 'rm -rf "$build"' EXIT
curl -fsSL -o "$build/ch341.c" \
  "https://raw.githubusercontent.com/gregkh/linux/v$version/drivers/usb/serial/ch341.c"
echo 'obj-m := ch341.o' > "$build/Makefile"
make -C "$headers" M="$build" modules

sudo install -D -m 644 "$build/ch341.ko" "/lib/modules/$kernel/updates/ch341.ko"
sudo depmod -a
sudo modprobe ch341
echo "Installed ch341 for $kernel"
