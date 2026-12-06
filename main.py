#!/usr/bin/env python3
"""Call the Bitcoin number — u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.

Program ini menulis SATU price call Bitcoin ke /output/entry.txt:
deterministik, tanpa network, tanpa randomness, stdlib only. Call-nya
satu angka spesifik plus satu kalimat reasoning — juri menilai
ketajaman dan spesifisitas reasoning, bukan apakah angkanya benar.

Call: Bitcoin closes 7 December at $41,900 — having lost $44,000 on
a 2.6% slide to $43,416, with thin Sunday liquidity and no visible
bid above $42,000, sellers keep control into the daily close.

Angka acuan (terverifikasi 6 Des 2026 08:23 WIB via CoinGecko):
BTC $43,416, -2.63% dalam 24 jam. Level kunci: support $44,000
jebol, bid terdekat di bawah $42,000 tipis, likuiditas Minggu tipis.

Revisi: "no visible bid above $42,000" dipilih atas "no bid stacked
above $42,000" — lebih jujur (order book tidak terlihat penuh) dan
lebih tajam sebagai alasan kenapa penjual memegang kendali; target
$41,900 dipertahankan karena berada di bawah $42,000 psikologis
namun di atas low likuiditas, jadi call-nya spesifik tanpa asal tebak.
"""

import os

LINE = (
    "Bitcoin closes 7 December at $41,900 — having lost $44,000 on "
    "a 2.6% slide to $43,416, with thin Sunday liquidity and no visible "
    "bid above $42,000, sellers keep control into the daily close."
)


def main() -> None:
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE.strip(), "must be exactly one line"
    assert "$41,900" in LINE, "must contain the price call"
    assert "7 December" in LINE, "must contain the dated horizon"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
