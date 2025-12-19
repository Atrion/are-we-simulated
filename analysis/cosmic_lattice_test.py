#!/usr/bin/env python3
"""
Cosmic lattice test (minimal reproducible pipeline with null tests)

- Reads a CSV with columns: event_id, ra_deg, dec_deg, energy_ev
- Builds a HEALPix map (counts or energy-weighted)
- Computes spherical-harmonic power spectrum C_ell
- Saves a Mollweide map and C_ell plot
- Optionally:
  * computes a cubic-symmetry score (six-cap statistic)
  * runs isotropic Monte Carlo null simulations (with optional exposure map)
    and estimates a z-score / p-value for the observed score

References:
- Beane, Davoudi, Savage (2012): lattice-like signatures, anisotropy at high energies (arXiv:1210.1847).
- HEALPix / healpy docs.
"""

import argparse
import numpy as np
import pandas as pd
import healpy as hp
import matplotlib.pyplot as plt
from pathlib import Path

def read_events(path):
    df = pd.read_csv(path)
    needed = {"ra_deg","dec_deg"}
    if not needed.issubset(df.columns):
        raise ValueError(f"CSV must contain columns: {needed}")
    return df

def ra_dec_to_theta_phi(ra_deg, dec_deg):
    theta = np.radians(90.0 - dec_deg)  # colatitude
    phi = np.radians(ra_deg)            # longitude
    return theta, phi

def make_healpix_map(df, nside=64, weight_by_energy=False):
    npix = hp.nside2npix(nside)
    sky_map = np.zeros(npix, dtype=float)
    theta, phi = ra_dec_to_theta_phi(df['ra_deg'].values, df['dec_deg'].values)
    pix = hp.ang2pix(nside, theta, phi)
    if weight_by_energy and 'energy_ev' in df.columns:
        for p, w in zip(pix, df['energy_ev'].values):
            sky_map[p] += w
    else:
        for p in pix:
            sky_map[p] += 1.0
    return sky_map

def compute_alm_power(sky_map, lmax=40):
    alm = hp.map2alm(sky_map, lmax=lmax)
    cl = hp.alm2cl(alm)
    ell = np.arange(len(cl))
    return ell, cl

def plot_map(sky_map, out='mollview_map.png'):
    hp.mollview(sky_map, title='Event map (Mollweide)')
    plt.savefig(out, dpi=200)
    print(f"[+] Saved map: {out}")

def plot_cl(ell, cl, out='cl_plot.png'):
    plt.figure()
    plt.semilogy(ell, cl, '-o')
    plt.xlabel('Multipole ℓ')
    plt.ylabel('C_ℓ (power)')
    plt.title('Spherical-harmonic power spectrum')
    plt.grid(True)
    plt.savefig(out, dpi=200)
    print(f"[+] Saved power spectrum: {out}")

def cubic_symmetry_score(sky_map, cap_radius_deg=20.0):
    """
    Compute a simple cubic-symmetry score: six caps centered on ±x, ±y, ±z
    in the map's Cartesian coordinates. The score is the standard deviation
    of the six cap means, normalized by the global mean.
    """
    nside = hp.get_nside(sky_map)
    npix = hp.nside2npix(nside)
    x, y, z = hp.pix2vec(nside, np.arange(npix))
    vecs = np.vstack([x, y, z]).T
    axes = [
        np.array([1.0, 0.0, 0.0]), np.array([-1.0, 0.0, 0.0]),
        np.array([0.0, 1.0, 0.0]), np.array([0.0, -1.0, 0.0]),
        np.array([0.0, 0.0, 1.0]), np.array([0.0, 0.0, -1.0]),
    ]
    cos_thr = np.cos(np.deg2rad(cap_radius_deg))
    means = []
    for axis in axes:
        axis = axis / np.linalg.norm(axis)
        dots = vecs @ axis
        mask = dots >= cos_thr
        if not np.any(mask):
            means.append(0.0)
        else:
            means.append(np.mean(sky_map[mask]))
    means = np.array(means, dtype=float)
    global_mean = np.mean(sky_map) if np.mean(sky_map) != 0 else 1.0
    score = np.std(means) / global_mean
    return float(score), means, global_mean

def simulate_isotropic_map(n_events, nside, exposure_map=None, rng=None):
    """
    Draw n_events pixels isotropically (or weighted by exposure_map) and
    accumulate counts into a HEALPix map.
    """
    if rng is None:
        rng = np.random.default_rng()
    npix = hp.nside2npix(nside)
    sky_map = np.zeros(npix, dtype=float)
    if exposure_map is not None:
        weights = np.maximum(exposure_map, 0.0).astype(float)
        if not np.any(weights):
            raise ValueError("Exposure map has all zeros.")
        weights = weights / np.sum(weights)
        pix = rng.choice(npix, size=n_events, p=weights)
    else:
        pix = rng.integers(0, npix, size=n_events)
    for p in pix:
        sky_map[p] += 1.0
    return sky_map

def run_nulls(obs_score, n_events, nside, n_sims=100, exposure_map=None, cap_radius_deg=20.0, out_prefix="null_scores"):
    """
    Run n_sims isotropic null simulations and compute cubic_symmetry_score for each.
    Save scores to disk and print a rough z-score/p-value.
    """
    rng = np.random.default_rng()
    scores = []
    for i in range(n_sims):
        sim_map = simulate_isotropic_map(n_events, nside, exposure_map=exposure_map, rng=rng)
        s, _, _ = cubic_symmetry_score(sim_map, cap_radius_deg=cap_radius_deg)
        scores.append(s)
    scores = np.array(scores, dtype=float)
    np.save(f"{out_prefix}.npy", scores)
    mu = scores.mean()
    sigma = scores.std(ddof=1) if len(scores) > 1 else 0.0
    if sigma > 0:
        z = (obs_score - mu) / sigma
    else:
        z = 0.0
    # one-sided p-value (obs_score >= null)
    ge = (scores >= obs_score).sum()
    p = (ge + 1.0) / (len(scores) + 1.0)
    print(f"[+] Null sims: mean={mu:.4g}, std={sigma:.4g}, z≈{z:.3g}, one-sided p≈{p:.3g}")
    return scores, mu, sigma, z, p

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--input', required=True, help='CSV with ra_deg, dec_deg [, energy_ev]')
    ap.add_argument('--nside', type=int, default=64)
    ap.add_argument('--energy-weighted', action='store_true')
    ap.add_argument('--lmax', type=int, default=40)
    ap.add_argument('--cubic-scan', action='store_true', help='Compute cubic-symmetry score')
    ap.add_argument('--cap-radius', type=float, default=20.0, help='Cap radius in degrees for cubic-symmetry score')
    ap.add_argument('--run-null', type=int, default=0, help='Number of isotropic null simulations to run')
    ap.add_argument('--exposure-map', type=str, default=None, help='Optional HEALPix FITS exposure map')
    args = ap.parse_args()

    df = read_events(args.input)
    n_events = len(df)

    sky_map = make_healpix_map(df, nside=args.nside, weight_by_energy=args.energy_weighted)
    plot_map(sky_map)
    ell, cl = compute_alm_power(sky_map, lmax=args.lmax)
    plot_cl(ell, cl)

    exposure = None
    if args.exposure_map is not None:
        exp_path = Path(args.exposure_map)
        if not exp_path.exists():
            raise FileNotFoundError(f"Exposure map not found: {exp_path}")
        exposure = hp.read_map(exp_path, verbose=False)
        if hp.get_nside(exposure) != args.nside:
            raise ValueError("Exposure map NSIDE must match the analysis NSIDE.")

    if args.cubic_scan or args.run_null > 0:
        obs_score, means, gmean = cubic_symmetry_score(sky_map, cap_radius_deg=args.cap_radius)
        print(f"[+] Cubic-symmetry score (six-cap std/global mean) = {obs_score:.4g}")
        print(f"    Cap means = {means}, global mean = {gmean:.4g}")

        if args.run_null > 0:
            print(f"[+] Running {args.run_null} null simulations...")
            run_nulls(
                obs_score,
                n_events,
                args.nside,
                n_sims=args.run_null,
                exposure_map=exposure,
                cap_radius_deg=args.cap_radius,
                out_prefix="null_scores"
            )

if __name__ == '__main__':
    main()
