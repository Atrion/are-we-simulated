#!/usr/bin/env python3
import sys, hashlib, pathlib

def sha256sum(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1<<20), b""):
            h.update(blk)
    return h.hexdigest()

if __name__ == "__main__":
    for p in sys.argv[1:]:
        p = pathlib.Path(p)
        print(p, sha256sum(p))
