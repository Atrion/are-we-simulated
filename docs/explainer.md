# Are We Simulated? PKD’s Metz Speech, the Simulation Argument, and Testable Clues

> “If you find this world bad, you should see some of the others.” — Philip K. Dick, Metz, Sept 24, 1977.

## 1. Why PKD still matters

Philip K. Dick’s Metz address reflects a lifelong obsession: **What is real?** Long before *The Matrix*, PKD explored ontologies where worlds fork, memories shift, and hidden administrators recompile reality. The talk describes visions, parallel timelines, and Gnostic-flavored metaphysics—provocative, personal, and mythic. It doesn’t “prove” anything, but it **frames the question**: could our ordinary world be **one version among many**, produced by forces offstage?

Recommended primary source: Archive.org item of the Metz speech: https://archive.org/details/pkdmetz

## 2. From fiction to philosophy: the Simulation Argument

In 2003, philosopher **Nick Bostrom** formalized a powerful trilemma:
1. Almost no civilizations reach posthuman capability; or
2. Posthuman civilizations rarely run large ancestor-simulations; or
3. **We are almost certainly living in a computer simulation.**

If (1) and (2) are false, simulated observers would vastly outnumber non‑simulated ones—so, probabilistically, we are likely simulated. This is **not** empirical proof; it is a **probabilistic** argument about technology, numbers, and incentives.

- Bostrom author PDF: https://simulation-argument.com/simulation.pdf

**What changes if this is right?** Philosopher **David Chalmers** argues that a richly detailed virtual world can be **genuinely real** for its inhabitants: virtual tables can be tables; virtual mountains, mountains. Discovering we’re in a simulation would be a **reclassification** of ontology, not an erasure of meaning.

- Chalmers author PDF: https://consc.net/papers/matrix.pdf

## 3. Physics proposals: could a simulation leave fingerprints?

If a simulator implements the universe on a **discrete lattice** (like today’s lattice QCD), subtle **rotational-symmetry breaking** or **cutoffs** at extreme energies might appear. Physicists **Silas R. Beane, Zohreh Davoudi, Martin J. Savage** proposed that **highest‑energy cosmic rays** might show such signatures, thereby **bounding** the lattice spacing. They suggest searching for **cubic** patterns in arrival directions and spectra.

- Beane, Davoudi, Savage (2012) arXiv: https://arxiv.org/abs/1210.1847  (PDF: https://arxiv.org/pdf/1210.1847.pdf)

### 3.1 What to look for (intuition)

- **Anisotropy**: deviations from isotropy aligned with **orthogonal axes**, hinting at cubic symmetry.
- **Energy cutoffs or spectral structure** at the highest energies that could, in exotic scenarios, reflect discretization.
- **Low‑order multipole anomalies** in spherical-harmonic power spectra (ℓ = 1, 2, 3…).

### 3.2 Why it’s hard

- Real observatories have **exposure biases** (sky coverage, duty cycles).
- Astrophysical sources and magnetic fields **already** produce anisotropies.
- A **null** result doesn’t rule out simulation (different substrate, smarter rendering). A **positive** result demands rigorous instrument/systematics checks.

## 4. What this repository provides

- **Primary texts** (downloaded by `scripts/fetch_assets.py`) so that readers can consult original sources in full.
- A **reproducible pipeline** (`analysis/cosmic_lattice_test.py`) using **HEALPix/healpy** to map events and compute spherical-harmonic power spectra.
- A **notebook** (`notebooks/demo_cosmic_analysis.ipynb`) to quickly try the workflow.
- A **data guide** (`DATA_SOURCES.md`) for obtaining public high‑energy datasets (cosmic rays, gamma rays).

## 5. Interpreting outcomes (responsibly)

- **No anomaly**: consistent with many scenarios (including simulation with clever rendering). Publish nulls; they constrain **some** classes of implementation (e.g., naive cubic lattices with coarse spacing).
- **Anisotropy found**: stress‑test against **exposure**, known sources, and independent datasets. Anisotropy ≠ “we’re simulated,” but it is a **result worth publishing** if instrument/systematic effects are excluded.

## 6. Broader angles (future expansions)

- **Gamma-ray and neutrino skies** as complementary high-energy probes. Fermi LAT provides rich photon datasets (see links below).
- **Complexity / compressibility** of physical laws: measure the compressibility of empirical laws/initial conditions vs. simulated ensembles (speculative; requires careful baselines).
- **Toy universes**: generate mock skies rendered on various lattices; test which metrics best recover the hidden lattice.

## 7. How to cite / link sources in your work

This project keeps full copies of texts under `third_party/` with attribution sidecars and also links to canonical hosts. When citing, prefer the **canonical link**, plus a note that a verified local copy exists in `third_party/` for reproducibility.

## 8. Links (canonical)

- PKD Metz speech (Archive.org): https://archive.org/details/pkdmetz
- Bostrom (2003): https://simulation-argument.com/simulation.pdf
- Beane et al. (2012): https://arxiv.org/abs/1210.1847
- Chalmers: https://consc.net/papers/matrix.pdf
- HEALPix: https://healpix.sourceforge.io/  — healpy docs: https://healpy.readthedocs.io/
- Pierre Auger Open Data: https://opendata.auger.org/
- Fermi LAT data: https://fermi.gsfc.nasa.gov/ssc/data/access/lat/


## 9. Monte Carlo nulls & cubic-symmetry score

The script `analysis/cosmic_lattice_test.py` also offers:

- **Isotropic Monte Carlo nulls**: repeatedly simulate isotropic skies (optionally weighted by a provided exposure map) with the same number of events as your data, then recompute the cubic-symmetry score each time.
- **Cubic-symmetry score**: a simple six-cap statistic built from average event density in six patches centered on ±x, ±y, ±z directions in map coordinates. The score is the standard deviation of these six means, normalized by the global mean.

The observed score can be compared to the null distribution to estimate a rough **z-score** and **p-value**. This does not prove a simulation if the score is high, but it can flag anisotropies that deserve further physical or instrumental investigation.
