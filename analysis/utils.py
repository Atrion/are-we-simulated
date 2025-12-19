import numpy as np
from astropy.coordinates import SkyCoord, AltAz, EarthLocation
import astropy.units as u
from astropy.time import Time

def azzen_to_radec(az_deg, zenith_deg, obstime_iso, lat_deg, lon_deg, elevation_m=1400):
    """
    Convert azimuth/zenith at a site and time to RA/Dec (ICRS).
    az_deg: azimuth degrees (0=N, 90=E)
    zenith_deg: degrees from zenith (0=zenith, 90=horizon)
    obstime_iso: ISO timestamp string (UTC)
    lat_deg, lon_deg: site lat/lon in degrees
    elevation_m: site elevation in meters
    """
    alt_deg = 90.0 - zenith_deg
    location = EarthLocation(lat=lat_deg*u.deg, lon=lon_deg*u.deg, height=elevation_m*u.m)
    obstime = Time(obstime_iso)
    altaz = AltAz(az=az_deg*u.deg, alt=alt_deg*u.deg, obstime=obstime, location=location)
    sky = SkyCoord(altaz)
    return sky.icrs.ra.deg, sky.icrs.dec.deg
