"""Presentation summaries derived from the validated track and pair tables."""
import pandas as pd


def reach_counts(tracks):
    bands = pd.cut(tracks.countries, [0, 1, 2, 3, float("inf")], labels=["1 country", "2 countries", "3 countries", "4+ countries"])
    return bands.value_counts(sort=False).rename_axis("Country reach").reset_index(name="Songs")


def recurrence_groups(tracks):
    bands = pd.cut(tracks.dates, [0, 1, 5, 10, float("inf")], labels=["1 date", "2–5 dates", "6–10 dates", "11+ dates"])
    return tracks.groupby(bands.rename("Observed dates"), observed=True).countries.agg(
        **{"Songs": "size", "Average countries": "mean"},
    ).reset_index()


def improvement_counts(pairs):
    improved = pairs.gain.gt(0).sum()
    result = pd.DataFrame({
        "Outcome": ["Improved later", "First rank stayed best"],
        "Pairs": [improved, len(pairs) - improved],
    })
    result["Share"] = result.Pairs / len(pairs) if len(pairs) else 0.0
    return result
