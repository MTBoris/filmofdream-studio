import bathy_fetch

SAMPLE = """Dataset {
    Grid {
    } elevation;
} GEBCO_2024.nc;
---------------------------------------------
elevation.elevation[2][3]
[0], -45, -46, 12
[1], -30, -2, 5

elevation.lat[2]
50.0010, 50.0177

elevation.lon[3]
-4.99, -4.97, -4.95
"""


def test_parse_dap_ascii_grid_with_maps():
    a = bathy_fetch.parse_dap_ascii(SAMPLE)
    assert a["elevation"].shape == (2, 3) and a["elevation"][0, 1] == -46 and a["elevation"][1, 2] == 5
    assert list(a["lat"]) == [50.001, 50.0177] and list(a["lon"]) == [-4.99, -4.97, -4.95]
