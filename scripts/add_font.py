#!/usr/bin/env python3
"""Puts the Arabic font into the source tree, masked.

usage: add_font.py FONT.otf SOURCE_DIR

The font's licence allows it inside a packaged app, but not as a downloadable font file. So it is never
committed here, and the app does not carry it as a plain font file. Font.swift undoes the mask.
"""
import pathlib
import sys

MASK = b"TA PLUS / taplus.app"


def apply_mask(data: bytes) -> bytes:
    return bytes(b ^ ((MASK[i % len(MASK)] + i // len(MASK)) & 0xFF) for i, b in enumerate(data))


def main() -> None:
    font = pathlib.Path(sys.argv[1]).read_bytes()
    if font[:4] not in (b"OTTO", b"\x00\x01\x00\x00"):
        sys.exit("This is not an OTF or TTF font.")
    masked = apply_mask(font)
    assert apply_mask(masked) == font
    target = pathlib.Path(sys.argv[2]) / "submodules/TelegramUI/Resources/Fonts/TAArabic.bin"
    target.write_bytes(masked)
    print(f"Added the Arabic font, {len(masked)} bytes.")


if __name__ == "__main__":
    main()
