"""Download a regional bathymetry grid (GEBCO, public domain) + Natural Earth coastlines for code maps (runs in GitHub Actions).

    python scripts/bathy_fetch.py NAME LAT0 LAT1 LON0 LON1 STRIDE OUTDIR

Sources, first that answers:
  1. GEBCO_2020 Grid (15 arc-second) on NOAA CoastWatch ERDDAP, griddap subset (.nc);
  2. GEBCO_2024 Grid on CEDA's THREDDS/OPeNDAP server (the BODC GEBCO archive), DAP2 .ascii subset.
Every STRIDE-th cell is taken (STRIDE 4 = 1 arc-minute). Writes OUTDIR/NAME.npz (lat, lon ascending; elevation int16 in metres,
negative = below today's sea level) and OUTDIR/NAME.json (grid, citation, request URL, licence, and Natural Earth 10m land
polygons of the same box, so maps can be previewed without cartopy).
The GEBCO Grid is placed in the public domain and may be used free of charge; the source must be acknowledged (citation below).
"""
import io
import json
import os
import re
import sys
import urllib.error
import urllib.request

import numpy as np

ERDDAP = "https://coastwatch.pfeg.noaa.gov/erddap/griddap/GEBCO_2020"
CEDA = ["https://dap.ceda.ac.uk/thredds/dodsC/bodc/gebco/global/gebco_2024/ice_surface_elevation/netcdf/GEBCO_2024.nc",
        "https://dap.ceda.ac.uk/thredds/dodsC/bodc/gebco/global/gebco_2024/ice_surface_elevation/netcdf/gebco_2024.nc"]
CITATIONS = {"GEBCO_2020": "GEBCO Compilation Group (2020) GEBCO 2020 Grid (doi:10.5285/a29c5465-b138-234d-e053-6c86abc040b9)",
             "GEBCO_2024": "GEBCO Compilation Group (2024) GEBCO 2024 Grid (doi:10.5285/1c44ce99-0a0d-5f4f-e063-7086abc0ea0f)"}
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) filmofdream-studio/1.0 (bathymetry for code maps)", "Accept": "*/*"}


def get(url, timeout=600):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout) as r:
            return r.read()
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"HTTP {e.code} for {url}: {e.read()[:300]!r}") from None


def fetch_erddap(lat0, lat1, lon0, lon1, stride):
    from scipy.io import netcdf_file
    url = f"{ERDDAP}.nc?elevation%5B({lat0}):{stride}:({lat1})%5D%5B({lon0}):{stride}:({lon1})%5D"
    with netcdf_file(io.BytesIO(get(url)), "r", mmap=False) as f:
        lat = np.array(f.variables["latitude"][:], dtype=np.float64)
        lon = np.array(f.variables["longitude"][:], dtype=np.float64)
        z = np.array(f.variables["elevation"][:]).astype(np.int16)
    return "GEBCO_2020", url, lat, lon, z


HEADER = re.compile(r"^([A-Za-z_][\w.]*)((?:\[\d+\])+)\s*$")


def parse_dap_ascii(text):
    """{last name component: numpy array} from a DAP2 .ascii response (1-D and 2-D arrays)."""
    out, name, rows = {}, None, []

    def flush():
        if name is not None and rows:
            out[name] = np.array(rows if isinstance(rows[0], list) else rows, dtype=np.float64)

    for ln in text.splitlines():
        ln = ln.strip()
        m = HEADER.match(ln)
        if m:
            flush()
            name, rows = m.group(1).split(".")[-1], []
            continue
        if name is None or not ln:
            continue
        if ln.startswith("["):   # 2-D row: "[i], v, v, ..."
            rows.append([float(v) for v in ln.split(",")[1:]])
        elif re.match(r"^-?\d", ln):
            rows.extend(float(v) for v in ln.split(","))
    flush()
    return out


def fetch_ceda(lat0, lat1, lon0, lon1, stride):
    i0, i1 = int((lat0 + 90) * 240), int((lat1 + 90) * 240)
    j0, j1 = int((lon0 + 180) * 240), int((lon1 + 180) * 240)
    errors = []
    for base in CEDA:
        try:
            print("CEDA dds:", get(base + ".dds", timeout=120).decode()[:500], flush=True)
            url = f"{base}.ascii?elevation%5B{i0}:{stride}:{i1}%5D%5B{j0}:{stride}:{j1}%5D"
            arrs = parse_dap_ascii(get(url).decode())
            z = arrs["elevation"].astype(np.int16)
            lat, lon = arrs["lat"], arrs["lon"]
            if z.shape != (len(lat), len(lon)):
                raise RuntimeError(f"shape {z.shape} vs lat {len(lat)} x lon {len(lon)}")
            return "GEBCO_2024", url, lat, lon, z
        except Exception as e:  # noqa: BLE001
            errors.append(str(e))
    raise RuntimeError("; ".join(errors))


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
    got, errors = None, []
    for f in (fetch_erddap, fetch_ceda):
        try:
            got = f(lat0, lat1, lon0, lon1, stride)
            break
        except Exception as e:  # noqa: BLE001
            print(f"{f.__name__} failed: {e}", flush=True)
            errors.append(f"{f.__name__}: {e}")
    if not got:
        sys.exit("no bathymetry source answered:\n" + "\n".join(errors))
    grid, url, lat, lon, z = got
    if lat[0] > lat[-1]:
        lat, z = lat[::-1], z[::-1]
    np.savez_compressed(os.path.join(outdir, name + ".npz"), lat=lat, lon=lon, elevation=z)
    src = "NOAA CoastWatch ERDDAP (dataset GEBCO_2020)" if grid == "GEBCO_2020" else "CEDA OPeNDAP (BODC GEBCO archive)"
    meta = {"source": f"{grid} Grid via {src}", "grid": grid, "citation": CITATIONS[grid],
            "licence": "The GEBCO Grid is placed in the public domain and may be used free of charge (attribution required).",
            "request": url, "stride_cells": stride, "shape": list(z.shape), "lat": [float(lat[0]), float(lat[-1])],
            "lon": [float(lon[0]), float(lon[-1])], "min_m": int(z.min()), "max_m": int(z.max()),
            "land_source": "Natural Earth 10m physical/land (public domain), clipped and simplified (0.005 deg)",
            "land": land_polygons((lon0, lat0, lon1, lat1))}
    json.dump(meta, open(os.path.join(outdir, name + ".json"), "w", encoding="utf-8"), ensure_ascii=False)
    print(grid, "grid", z.shape, "lat", lat[0], lat[-1], "lon", lon[0], lon[-1], "elev", z.min(), z.max(), "land polys", len(meta["land"]))


if __name__ == "__main__":
    if len(sys.argv) != 8:
        sys.exit(__doc__)
    main(*sys.argv[1:])
