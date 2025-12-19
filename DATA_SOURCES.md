# Data Sources & How to Download

> Place downloaded files in `data/`. Large files should not be committed; use Git LFS if needed.

## A) Pierre Auger Open Data (cosmic rays)

- Portal: https://opendata.auger.org/
- Dataset listing: https://opendata.auger.org/data.php

### Steps
1. Go to the data page and select the Surface Detector (SD) event catalogs (CSV/JSON).
2. Download the event summaries and save as `data/auger_events.csv` (or similar).
3. Columns often include zenith/azimuth and event time. To convert to RA/Dec, use site coordinates and event timestamps (see `analysis/utils.py`).

**Exposure**: Always consult the portal’s documentation for exposure and quality cuts; instrument coverage is not uniform over the sky.

## B) Fermi LAT (gamma rays)

- Access portal: https://fermi.gsfc.nasa.gov/ssc/data/access/lat/

### Steps
1. Use the LAT data query pages to select time range, energy threshold (e.g., > 50 GeV), and region (or full sky).
2. Download photon event lists (FITS). Convert to CSV with RA/Dec/Energy using `astropy` and the example notebook.

## C) (Optional) Telescope Array (cosmic rays)

- Check official collaboration pages for public releases. URLs occasionally change; mirror links exist via institutional pages.
- When available, follow instructions to obtain arrival-direction catalogs; convert to the standard CSV format below.

## CSV format expected by the analysis script

`analysis/cosmic_lattice_test.py` expects at minimum:

```csv
event_id,ra_deg,dec_deg,energy_ev
1, 310.2, -15.4, 5.0e19
2, 121.6,  22.1, 7.2e19
...
```

If your source provides **zenith/azimuth**, convert using event time and site location (see `analysis/utils.py` for an example conversion function).
