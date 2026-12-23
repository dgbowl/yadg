import os
import pickle
from pathlib import Path

import pytest
from dgbowl_schemas.yadg.dataschema_7_0.filetype import FHI_csv

from yadg.extractors.fhimcpt.csv import extract

from .utils import compare_datatrees


@pytest.mark.parametrize(
    "infile",
    [
        "measurement.csv",
    ],
)
def test_fhimcpt_csv(infile, datadir):
    os.chdir(datadir)
    ret = extract(
        Path(infile),
        parameters=FHI_csv(filetype="fhimcpt.csv", parameters={}).parameters,
        encoding="utf8",
        locale="en_GB",
        timezone="Europe/Berlin",
    )
    outfile = f"{infile}.pkl"
    with open(outfile, "rb") as inp:
        ref = pickle.load(inp)
    print(f"{ret=}")
    compare_datatrees(ret, ref, thislevel=True)
