# are-we-simulated

A research + code lab that fuses Philip K. Dick’s **1977 Metz speech** (“If You Find This World Bad, You Should See Some of the Others”) with modern **simulation theory** in philosophy and physics. We collect primary sources and build **reproducible tests** that *could* reveal simulation-like signatures—honestly noting limits and alternatives.

> “If you find this world bad, you should see some of the others.” — Philip K. Dick, Metz, Sept 24, 1977.

## What’s here

- **Primary texts** (fetched via script):
  - Philip K. Dick’s Metz speech (text/audio) from Archive.org (CC BY-NC-SA or CC BY-NC-ND on alternate item).
  - Nick Bostrom, *Are You Living in a Computer Simulation?* (2003) (author PDF).
  - Silas R. Beane, Z. Davoudi, M. J. Savage, *Constraints on the Universe as a Numerical Simulation* (2012) (arXiv).
  - David J. Chalmers, *The Matrix as Metaphysics* (author PDF).

- **Long-form explainer** connecting PKD’s themes to the simulation argument and empirical proposals: `docs/explainer.md`.

- **Empirical test** (Python):
  - `analysis/cosmic_lattice_test.py`: HEALPix-based pipeline that maps very-high-energy cosmic-ray arrivals and computes spherical-harmonic power spectra to look for **lattice-like anisotropies** as suggested by Beane et al. (2012).
  - Jupyter notebook: `notebooks/demo_cosmic_analysis.ipynb`.

- **Data source guide** with step-by-step downloads:
  - Pierre Auger Open Data (event catalogs, JSON/CSV).
  - Fermi LAT gamma-ray data portal.

## Monte Carlo null tests & cubic-symmetry scan

You can optionally:
- run **isotropic Monte Carlo null simulations** to estimate how unusual your map’s anisotropy is;
- compute a simple **cubic-symmetry score** (six-cap statistic) and compare it to the null distribution;
- use an optional **exposure map** (HEALPix FITS) so null maps respect detector coverage.

These options are exposed in `analysis/cosmic_lattice_test.py` via:

```bash
python analysis/cosmic_lattice_test.py \\
  --input data/auger_events.csv \\
  --nside 64 \\
  --cubic-scan \\
  --run-null 500 \\
  --exposure-map path/to/exposure.fits
```

This will:
- compute and print the observed cubic-symmetry score;
- generate `null_scores.npy` (array of null scores);
- print an approximate z-score and p-value for the observed map under the null.


## Built-in synthetic dataset

If you just want to try things without downloading real data yet, the repo includes a small synthetic isotropic sky:

- `data/synthetic_isotropic.csv` — 2000 fake events with uniform RA/Dec and random energies.

You can run, for example:

```bash
python analysis/cosmic_lattice_test.py   --input data/synthetic_isotropic.csv   --nside 64   --cubic-scan   --run-null 200
```

Then open:

- `notebooks/demo_cosmic_analysis.ipynb` for a quick map + C_ℓ look;
- `notebooks/null_visualization.ipynb` to visualize the null-score distribution.


## Quick start

```bash
# 1) clone and enter
git clone https://github.com/YOURUSER/are-we-simulated.git
cd are-we-simulated

# 2) create venv + install deps
python -m venv .venv
# Linux/macOS:
source .venv/bin/activate
# Windows (PowerShell):
.venv\Scripts\Activate.ps1

pip install -r requirements.txt

# 3) fetch third-party texts (speech + PDFs) with proper attribution
python scripts/fetch_assets.py

# 4) get data (see DATA_SOURCES.md); for example, put a CSV at data/auger_events.csv

# 5) run the analysis
python analysis/cosmic_lattice_test.py --input data/auger_events.csv --nside 64

# outputs: mollview_map.png, cl_plot.png
```

## What this *can* and *cannot* do

- ✅ Reproduce published **anisotropy-style** checks and explore whether cubic-symmetry hints appear at the highest energies.
- ❌ **Cannot** prove we’re in a simulation. Signals can have astrophysical/instrumental causes; a null result isn’t decisive.

## License

- **Code**: MIT (see `LICENSE`).  
- **Third-party texts**: stored under `third_party/` with their **original licenses and attribution** (see `docs/SPEECH_LICENSE.md` and sidecar `.LICENSE.txt` files). PKD Metz speech is fetched from Archive.org; academic PDFs are downloaded from their canonical hosts.

## Key links (canonical sources)

- PKD Metz speech (Archive item): https://archive.org/details/pkdmetz  
- Alt Metz upload: https://archive.org/details/pkd1977  
- Bostrom author PDF: https://simulation-argument.com/simulation.pdf  
- Beane et al. (arXiv): https://arxiv.org/abs/1210.1847 (PDF: https://arxiv.org/pdf/1210.1847.pdf)  
- Chalmers author PDF: https://consc.net/papers/matrix.pdf  
- HEALPix: https://healpix.sourceforge.io/  — healpy docs: https://healpy.readthedocs.io/  
- Pierre Auger Open Data: https://opendata.auger.org/  
- Fermi LAT data: https://fermi.gsfc.nasa.gov/ssc/data/access/lat/

## A few good primers

See `docs/REFERENCES.md` for a curated list and context.
