#!/usr/bin/env python3
from pathlib import Path
import sys

def strip_private_use(text: str) -> str:
    # Remove BMP Private Use Area U+E000..U+F8FF
    return text.translate({c: None for c in range(0xE000, 0xF900)})

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: strip_pua.py <file> [<file> ...]")
        sys.exit(1)
    for fname in sys.argv[1:]:
        p = Path(fname)
        s = p.read_text(encoding="utf-8")
        p.write_text(strip_private_use(s), encoding="utf-8")
        print(f"Cleaned {p}")
