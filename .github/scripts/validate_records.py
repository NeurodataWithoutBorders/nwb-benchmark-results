"""Check new benchmark records with the loaders of nwb-benchmarks. Give the paths from the repository root."""

import json
import pathlib
import sys

from nwb_benchmarks.database import Environment, Machine, Results
from nwb_benchmarks.setup._configure_machine import get_machine_file_checksum
from nwb_benchmarks.utils import get_dictionary_checksum


def check(path: pathlib.Path) -> None:
    folder = path.parts[0]
    record = {"results": Results, "machines": Machine, "environments": Environment}[folder].safe_load_from_json(path)
    assert record is not None, "nwb-benchmarks skips this file: its version is too old or its structure is unknown"
    record.to_dataframe()  # What the analysis does next, which fails for values of mixed types

    content = json.loads(path.read_text())
    if folder == "results":
        assert record.results, "holds no results"
        for kind in ("environment", "machine"):
            reference = pathlib.Path(f"{kind}s", f"{kind}-{content[f'{kind}_id']}.json")
            assert reference.exists(), f"refers to {reference}, which does not exist"
    else:
        get_checksum = get_machine_file_checksum if folder == "machines" else get_dictionary_checksum
        name = f"{folder.removesuffix('s')}-{get_checksum(content)}.json"
        assert path.name == name, f"the file name does not match the content, which gives {name}"
    if folder == "environments":
        assert hasattr(record, "pynwb"), "does not list pynwb, so the benchmarks did not run in this environment"


failed = False
for argument in sys.argv[1:]:
    try:
        check(pathlib.Path(argument))
        print(f"ok: {argument}")
    except Exception as error:
        failed = True
        print(f"FAILED: {argument}: {type(error).__name__}: {error}")
sys.exit(failed)
