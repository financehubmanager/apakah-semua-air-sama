#!/usr/bin/env python3
"""Entry v2 — bounty "Apakah semua air sama?"
(u-coral-stork-91-apakah-semua-air-sama-09b3382a).

Writes one line of Indonesian text to /output/entry.txt.
Deterministic, stdlib only, no network/clock/random/env.

v2 memperbaiki v1 (FIX_REPORT.md): beat kedua kini fakta/peristiwa baru
(air keran yang sudah direbus 10 menit ujungnya cuma buat siram tanaman)
plus detail terukur di paruh kedua ("10 menit").
"""

import os

ENTRY = (
    "Tidak. Air kelapa Rp10 ribu segelas langsung kuteguk di pinggir jalan, "
    "air keran gratis kurebus 10 menit, ujungnya cuma buat siram tanaman."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
