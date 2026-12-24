# MR200 LTE LuCI app

Custom LuCI status and diagnostics pages for Archer MR200 v1 with Huawei ME909s-120 over USB NCM.

- Modem status and signal readout (after AT port configuration).
- Fixed read-only AT diagnostics allowlist.
- Band manager shown but disabled pending confirmation of the exact modem firmware command set.
- System/light/dark theme preference.
- SMS backend included but not exposed in the initial UI pending hardware testing.

Configure the AT port only after identifying it from USB interface descriptions and testing it locally:
`uci set mr200lte.main.at_port='/dev/ttyUSBx'; uci commit mr200lte`

Band locking must not be enabled until the module firmware revision and command set are confirmed.
