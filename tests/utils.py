import json
import pickle
from pathlib import Path

import xarray as xr
import yaml
from dgbowl_schemas.yadg import to_dataschema

import yadg.core


def datagram_from_file(infile):
    with open(infile, "r") as f:
        if infile.endswith("json"):
            schema = json.load(f)
        else:
            schema = yaml.safe_load(f)
    ds = to_dataschema(**schema)
    return yadg.core.process_schema(ds)


def compare_datatrees(
    ret: xr.DataTree,
    ref: xr.DataTree,
    atol: float = 1e-6,
    thislevel=False,
    descend=False,
    uncertainties=True,
):
    if thislevel:
        check_attrs(ret.attrs, ref.attrs)

    for k in ref:
        if k.endswith("_uncertainty") and uncertainties is False:
            continue
        assert k in ret, f"Entry {k!r} not present in result DataTree."

    for k in ret:
        if k.endswith("_uncertainty") and uncertainties is False:
            continue
        assert k in ref, f"Entry {k!r} not present in reference DataTree."

        if isinstance(ret[k], xr.DataTree):
            compare_datatrees(
                ret[k],
                ref[k],
                atol=atol,
                thislevel=descend,
                descend=descend,
                uncertainties=uncertainties,
            )
        elif isinstance(ret[k], (xr.Dataset, xr.DataArray)):
            try:
                xr.testing.assert_allclose(ret[k], ref[k], atol=atol)
            except AssertionError as e:
                e.args = (e.args[0] + f"\nError happened on key: {k!r}\n",)
                raise e
            # if thislevel:
            #    check_attrs(ref.attrs, ret.attrs)
        else:
            raise RuntimeError(f"Unknown entry {k!r} of type {type(k)!r}.")


def check_attrs(ret: dict, ref: dict):
    for k in ret.keys():
        if k in {
            "yadg_process_date",
            "yadg_process_DataSchema",
            "yadg_extract_date",
            "yadg_version",
            "yadg_command",
        }:
            continue
        elif k.startswith("yadg_") or k in {
            "original_metadata",
            "fulldate",
        }:
            pass
        else:
            raise AssertionError(
                f"Metadata entry {k!r} is not allowed at this level of DataTree."
            )
        if k == "yadg_extract_Extractor":
            assert json.loads(ret[k]) == json.loads(ref[k])
        else:
            assert ret[k] == ref[k], str(k)


def check_file(fname, kwargs, func):
    ret = func(Path(fname), **kwargs)
    outfile = f"{fname}.pkl"
    with open(outfile, "rb") as inp:
        ref = pickle.load(inp)
    compare_datatrees(ret, ref, thislevel=True)
    return ret
