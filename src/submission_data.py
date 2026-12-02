"""Load the disclosure-limited analytical summary shipped with the reviewer app."""
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


def read_summary():
    with (DATA / "submission_summary.json").open(encoding="utf8") as source:
        payload = json.load(source)
    coverage = payload["coverage"]
    for key in ("first", "last", "eligible_first", "eligible_last"):
        coverage[key] = pd.Timestamp(coverage[key])
    result = {"coverage": coverage}
    for table, entity in (("artists", "artist"), ("tracks", "track")):
        frame = pd.DataFrame(payload[table]).set_index(entity)
        for key in ("first", "last"):
            frame[key] = pd.to_datetime(frame[key], format="%Y-%m")
        result[table] = frame
    for table in ("artist_markets", "track_markets", "monthly", "outcomes"):
        result[table] = pd.DataFrame(payload[table])
    return result
