import os
from pathlib import Path

import pytest
import xarray as xr
from dgbowl_schemas.yadg.dataschema_7_0 import ExtractorFactory

from yadg.extractors import extract, extract_from_bytes

from .utils import compare_datatrees


@pytest.mark.parametrize(
    "filetype, infile",
    [
        ("eclab.mpr", "cp.mpr"),
        ("eclab.mpt", "cp.mpt"),
        ("agilent.ch", "hplc.CH"),
        ("agilent.dx", "hplc.dx"),
        ("phi.spe", "xps.spe"),
        ("panalytical.xrdml", "xrd.xrdml"),
        ("touchstone.snp", "picovna.s1p"),
        ("ezchrom.asc", "230324.dat.asc"),
        ("ezchrom.dat", "230324.dat"),
        ("picolog.tc08", "20220723-porosity-study-15p-Cu-200mA-longrun-07.picolog"),
    ],
)
def test_yadg_extractors_extract_with_metadata(filetype, infile, datadir, tmp_path):
    os.chdir(datadir)
    outfile = f"{infile}.nc"
    ret = extract(
        filetype=filetype, path=Path(infile), locale="en_GB", timezone="Europe/Berlin"
    )
    ret.to_netcdf(tmp_path / f"{outfile}.tmp", engine="h5netcdf")
    ref = xr.open_datatree(outfile, engine="h5netcdf")
    compare_datatrees(ret, ref, thislevel=True, descend=True)


def test_yadg__extractors_extract_str(datadir):
    """Extract accepts a str path."""
    os.chdir(datadir)
    extract("eclab.mpr", "cp.mpr")


def test_yadg_extractors_extract_from_bytes(datadir):
    """Regression test for extract_from_bytes."""
    os.chdir(datadir)
    extractor = ExtractorFactory(
        extractor={
            "filetype": "eclab.mpr",
            "timezone": "Europe/Berlin",
            "locale": "en_GB",
        }
    ).extractor
    with open("cp.mpr", "rb") as f:
        source = f.read()
    ret = extract_from_bytes(source=source, extractor=extractor)
    ref = xr.open_datatree("cp.mpr.nc", engine="h5netcdf")
    compare_datatrees(ret, ref, thislevel=True, descend=True)
