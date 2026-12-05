"""Download a regional bathymetry grid (GEBCO, public domain) + Natural Earth coastlines for code maps (runs in GitHub Actions).

    python scripts/bathy_fetch.py NAME LAT0 LAT1 LON0 LON1 STRIDE OUTDIR

Source: GEBCO_2020 Grid (15 arc-second) served by NOAA CoastWatch ERDDAP (dataset GEBCO_2020), subset by griddap, every
STRIDE-th cell (STRIDE 4 = 1 arc-minute). Writes OUTDIR/NAME.npz (lat, lon, elevation int16, metres, negative = below sea
level) and OUTDIR/NAME.json (source, citation, request URL, licence, Natural Earth land polygons of the same box at 10m, for
local previews without cartopy). The GEBCO Grid is placed in the public domain; attribution required:
"GEBCO Compilation Group (2020) GEBCO 2020 Grid (doi:10.5285/a29c5465-b138-234d-e053-6c86abc040b9)".
"""
import io
import json
import os
import sys
import urllib.request

import numpy as np

ERDDAP = "https://coastwatch.pfeg.noaa.gov/erddap/griddap/GEBCO_2020"
CITATION = "GEBCO Compilation Group (2020) GEBCO 2020 Grid (doi:10.5285/a29c5465-b138-234d-e053-6c86abc040b9)"
UA = {"User-Agent": "filmofdream-studio (bathymetry for code maps)"}


def get(url, timeout=600):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout) as r:
        return r.read()


def fetch_grid(lat0, lat1, lon0, lon1, stride):
    from scipy.io import netcdf_file
    url = f"{ERDDAP}.nc?elevation%5B({lat0}):{stride}:({lat1})%5D%5B({lon0}):{stride}:({lon1})%5D"
    raw = get(url)
    with netcdf_file(io.BytesIO(raw), "r", mmap=False) as f:
        lat = np.array(f.variables["latitude"][:], dtype=np.float64)
        lon = np.array(f.variables["longitude"][:], dtype=np.float64)
        z = np.array(f.variables["elevation"][:]).astype(np.int16)
    return url, lat, lon, z


def land_polygons(bbox):
    import cartopy.io.shapereader as shpreader
    from shapely.geometry import box
    region = box(*bbox)
    out = []
    for g in shpreader.Reader(shpreader.natural_earth(resolution="10m", category="physical", name="land")).geometries():
        g = g.intersection(region)
        for p in (g.geoms if hasattr(g, "geoms") else [g]):
            if hasattr(p, "exterior") and p.area > 1e-4:
                out.append([[round(x, 4), round(y, 4)] for x, y in p.simplify(0.005).exterior.coords])
    return out


def main(name, lat0, lat1, lon0, lon1, stride, outdir):
    lat0, lat1, lon0, lon1, stride = float(lat0), float(lat1), float(lon0), float(lon1), int(stride)
    os.makedirs(outdir, exist_ok=True)
    das = get(ERDDAP + ".das").decode("utf-8", "replace")
    url, lat, lon, z = fetch_grid(lat0, lat1, lon0, lon1, stride)
    if lat[0] > lat[-1]:
        lat, z = lat[::-1], z[::-1]
    np.savez_compressed(os.path.join(outdir, name + ".npz"), lat=lat, lon=lon, elevation=z)
    meta = {"source": "GEBCO_2020 Grid via NOAA CoastWatch ERDDAP (dataset GEBCO_2020)", "citation": CITATION,
            "licence": "The GEBCO Grid is placed in the public domain and may be used free of charge (attribution required).",
            "request": url, "stride_cells": stride, "shape": list(z.shape), "lat": [float(lat[0]), float(lat[-1])],
            "lon": [float(lon[0]), float(lon[-1])], "min_m": int(z.min()), "max_m": int(z.max()),
            "erddap_das_head": das[:3000],
            "land_source": "Natural Earth 10m physical/land (public domain), clipped and simplified (0.005 deg)",
            "land": land_polygons((lon0, lat0, lon1, lat1))}
    json.dump(meta, open(os.path.join(outdir, name + ".json"), "w", encoding="utf-8"), ensure_ascii=False)
    print("grid", z.shape, "lat", lat[0], lat[-1], "lon", lon[0], lon[-1], "elev", z.min(), z.max(), "land polys", len(meta["land"]))


if __name__ == "__main__":
    if len(sys.argv) != 8:
        sys.exit(__doc__)
    main(*sys.argv[1:])
