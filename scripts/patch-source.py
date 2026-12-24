#!/usr/bin/env python3
from pathlib import Path
import re
root = Path("source")
dts = root / "target/linux/ramips/dts/mt7620a_tplink_archer-mr200.dts"
mk = root / "target/linux/ramips/image/mt7620.mk"
s = dts.read_text()
old = '''\t\t\tpartition@20000 {
\t\t\t\tcompatible = "tplink,firmware";
\t\t\t\tlabel = "firmware";
\t\t\t\treg = <0x20000 0x7b0000>;
\t\t\t};

\t\t\tpartition@7d0000 {
\t\t\t\tlabel = "rom";'''
new = '''\t\t\tpartition@20000 {
\t\t\t\tcompatible = "tplink,firmware";
\t\t\t\tlabel = "firmware";
\t\t\t\treg = <0x20000 0xfa0000>;
\t\t\t};

\t\t\tpartition@fc0000 {
\t\t\t\tlabel = "reserved";
\t\t\t\treg = <0xfc0000 0x10000>;
\t\t\t\tread-only;
\t\t\t};

\t\t\tpartition@fd0000 {
\t\t\t\tlabel = "rom";'''
if s.count(old) != 1:
    raise SystemExit("MR200 v1 DTS partition block not found exactly once.")
s = s.replace(old, new)
for a, b in [
    ("reg = <0x7d0000 0x10000>", "reg = <0xfd0000 0x10000>"),
    ("partition@7e0000", "partition@fe0000"),
    ("reg = <0x7e0000 0x10000>", "reg = <0xfe0000 0x10000>"),
    ("partition@7f0000", "partition@ff0000"),
    ("reg = <0x7f0000 0x10000>", "reg = <0xff0000 0x10000>"),
]:
    if s.count(a) != 1:
        raise SystemExit("Expected one occurrence of " + a)
    s = s.replace(a, b)
if "reg = <0xfd0000 0x10000>" not in s:
    raise SystemExit("ROM relocation validation failed.")
dts.write_text(s)

s = mk.read_text()
pattern = re.compile(r"(define Device/tplink_archer-mr200\n.*?)(endef\nTARGET_DEVICES \+= tplink_archer-mr200)", re.S)
m = pattern.search(s)
if not m:
    raise SystemExit("MR200 v1 image profile not found.")
block = m.group(1)
if "TPLINK_FLASHLAYOUT := 8MLmtk" not in block or "IMAGE_SIZE := 7872k" not in block:
    raise SystemExit("Unexpected MR200 image profile baseline.")
block = block.replace("IMAGE_SIZE := 7872k", "IMAGE_SIZE := 16000k")
block = block.replace("TPLINK_FLASHLAYOUT := 8MLmtk", "TPLINK_FLASHLAYOUT := 16Mmtk")
block = re.sub(
    r"DEVICE_PACKAGES := .*?(?=\n  DEVICE_MODEL :=)",
    "DEVICE_PACKAGES := kmod-mt76x0e kmod-usb2 kmod-usb-net-rndis \\\\\n\tkmod-usb-net-cdc-ncm kmod-usb-net-huawei-cdc-ncm \\\\\n\tkmod-usb-serial-option kmod-usb-wdm comgt-ncm luci-proto-ncm \\\\\n\tluci-app-mr200lte picocom",
    block,
    flags=re.S
)
s = s[:m.start(1)] + block + s[m.end(1):]
mk.write_text(s)
print("Patched MR200 v1 DTS and 16 MiB TP-Link image profile.")
