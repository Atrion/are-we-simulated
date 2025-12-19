#!/usr/bin/env python3
"""
Fetches third-party texts into third_party/ with license sidecars.

- PKD Metz speech (Archive.org) -> third_party/pkd/
- Bostrom 2003 (author PDF)     -> third_party/papers/
- Beane et al. 2012 (arXiv)     -> third_party/papers/
- Chalmers 'Matrix as Metaphysics' -> third_party/papers/

Each file gets a companion .LICENSE.txt recording source URL and license note.
"""
import os, hashlib, pathlib, sys
from urllib.parse import urlparse
import requests
from tqdm import tqdm

BASE = pathlib.Path(__file__).resolve().parents[1]
TP   = BASE / "third_party"
PKD  = TP / "pkd"
PAP  = TP / "papers"

for p in (TP, PKD, PAP):
    p.mkdir(parents=True, exist_ok=True)

ASSETS = [
    {
        "url": "https://archive.org/download/pkdmetz/pkdmetz_text.txt",
        "out": PKD / "pkd-metz-1977_text.txt",
        "license_note": "CC BY-NC-SA (as indicated on Archive.org item)",
        "source": "https://archive.org/details/pkdmetz"
    },
    {
        "url": "https://archive.org/download/pkdmetz/pkdmetz_text.pdf",
        "out": PKD / "pkd-metz-1977_text.pdf",
        "license_note": "CC BY-NC-SA (as indicated on Archive.org item)",
        "source": "https://archive.org/details/pkdmetz"
    },
    {
        "url": "https://simulation-argument.com/simulation.pdf",
        "out": PAP / "bostrom_2003_simulation_argument.pdf",
        "license_note": "Author PDF; © Nick Bostrom; hosted at simulation-argument.com",
        "source": "https://simulation-argument.com/"
    },
    {
        "url": "https://arxiv.org/pdf/1210.1847.pdf",
        "out": PAP / "beane_davoudi_savage_2012_constraints.pdf",
        "license_note": "arXiv distribution; © authors",
        "source": "https://arxiv.org/abs/1210.1847"
    },
    {
        "url": "https://consc.net/papers/matrix.pdf",
        "out": PAP / "chalmers_matrix_as_metaphysics.pdf",
        "license_note": "Author PDF; © David J. Chalmers",
        "source": "https://consc.net/papers/matrix.pdf"
    },
]

def download(u, outpath: pathlib.Path):
    r = requests.get(u, stream=True, timeout=60)
    r.raise_for_status()
    total = int(r.headers.get("content-length", 0))
    outpath.parent.mkdir(parents=True, exist_ok=True)
    with open(outpath, "wb") as f, tqdm(total=total, unit="B", unit_scale=True, desc=outpath.name) as bar:
        for chunk in r.iter_content(8192):
            if chunk:
                f.write(chunk)
                bar.update(len(chunk))

def write_sidecar(asset):
    lic_text = f"""Source: {asset['source']}
Downloaded: {asset['url']}
License note (per source): {asset['license_note']}

This file is included under its original terms. No rights beyond those licenses are claimed by this repository.
If you are the rightsholder and prefer removal, please open an issue.
"""
    sidecar = pathlib.Path(str(asset["out"]) + ".LICENSE.txt")
    sidecar.write_text(lic_text, encoding="utf-8")

def sha256sum(path):
    import hashlib
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1<<20), b""):
            h.update(blk)
    return h.hexdigest()

def main():
    print("Fetching third-party assets...")
    for a in ASSETS:
        try:
            download(a["url"], a["out"])
            write_sidecar(a)
            print(f"OK: {a['out']}  sha256={sha256sum(a['out'])}")
        except Exception as e:
            print(f"Failed: {a['url']} -> {a['out']}  ({e})", file=sys.stderr)

if __name__ == "__main__":
    main()
