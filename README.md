# Afrobeats Beyond Borders — From African Roots to Global Recognition

An interactive data analytics capstone that examines how Afrobeats songs and artists appear across Spotify country charts. The findings give independent artists and music managers a starting point for planning follow-up campaigns and testing audience fit in new markets.

**Author:** Christiana Thomas Elumelu · [GitHub profile](https://github.com/BigestTee)

[Live Streamlit app](https://afrobeats-beyond-borders-cjeev6enyevceat5paddwy.streamlit.app/) · [Project repository](https://github.com/BigestTee/Afrobeats-Beyond-Borders)

## Research objectives and business questions

| Objective | Business question |
| --- | --- |
| Measure persistence | Which artists appeared most often on comparable sampled chart dates? |
| Compare artist credits | How did persistence and country reach vary between one-credit and multiple-credit songs? |
| Describe chart lifecycles | How long were songs observed, and how often did a later sampled rank improve on the first? |
| Assess market breadth | How concentrated was country reach, and did frequently observed songs tend to reach more countries? |

## Dataset overview

| Scope | Coverage |
| --- | --- |
| Full Spotify Top 200 export | 324,800 records, 31,376 track IDs, 146 dates, and 37 country charts plus Global, from 4 January 2024 to 15 October 2026 |
| Validated Afrobeats sample | 57 song credits matched to 68 Spotify IDs, with 930 country observations and 9 Global observations across 37 comparable dates through 8 October 2026 |

## Methodology

The study matches a shortlist referenced to the Official UK Afrobeats Chart, normalizes credits, groups recording versions under the validated matching rules, and uses dates with complete coverage across all 38 charts. Country analyses exclude Global. Measures include distinct appearance dates, country reach, HHI, Spearman rank correlation, and changes from first to best observed rank for song–country pairs with at least two sampled dates. [Definitions and calculations](METHODOLOGY.md)

## Key findings

- **GIMS appeared on all 37 comparable dates.**
- **Multiple-credit songs had a median of six observed dates, compared with five for one-credit songs.** Both groups reached a median of one country overall and zero outside Nigeria.
- **36 of 57 songs charted in one country.** Observed recurrence and country reach had a Spearman correlation of **0.64**.
- **72 of 133 eligible song–country pairs improved after their first observed appearance (54.1%).** The other 61 had already reached their observed best rank on the first sampled date.

## Dashboard features

- **Home** introduces the research and explains the two dataset scopes.
- **History** presents sourced profiles and traces the development of Afrobeat and Afrobeats.
- **Analysis** includes six interactive charts, accessible data tables, a song lifecycle selector, and an artist and song explorer.
- **Solutions** connects the findings to release planning, market development and outreach, with four sourced collaboration case studies.
- **References** documents provenance, measurement rules, limitations and image credits.

## Strategic recommendations

Plan follow-up promotion around repeated chart visibility and verify it with audience data. Choose collaborators for creative fit and complementary audiences. Where chart visibility is concentrated in one country, use listener or creator data to identify a second market and run a small test before increasing spend.

## Tools and project structure

Python 3.12, pandas, Plotly and Streamlit power the analysis display. The tests use Python’s unittest framework and Streamlit AppTest.

| Path | Purpose |
| --- | --- |
| `app.py`, `.streamlit/config.toml` | Five-page Streamlit application and editorial theme |
| `data/submission_summary.json` | Derived analytics used by the app |
| `src/` | Summary reader, presentation calculations and sourced editorial content |
| `assets/` | Artwork, photographs and credit manifests |
| `tests/` | Data-disclosure, aggregate-result and application regression tests |
| `METHODOLOGY.md` | Research methods, limitations and references |

## Installation

Create and activate a Python 3.12 virtual environment, then run:

```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
python -m unittest discover -s tests -v
```

## Research limitations

Sampled dates are unevenly spaced. The UK chart-referenced shortlist, differences in release ages, and recording-version ambiguity limit generalization. Observational comparisons cannot establish causation or measure total listeners, audience growth or campaign effectiveness.

## Data Availability

The app uses derived analytical summaries and month-level appearance counts. It keeps source chart files, Spotify IDs, stream counts, research workbooks and individual rank records outside the release. Source credit goes to Güncel Gürsel Artıktay (2026), *National music charts on YouTube and Spotify, 43 countries, May 2018 to October 2026*, version 1.0.0. The project uses and transforms the 2024–2026 Spotify portion. The deposit applies CC BY 4.0 to its data and documentation and identifies platform terms for chart-listing redistribution. [Source dataset and reuse notice](https://doi.org/10.5281/zenodo.23644526) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [Spotify Terms of Use](https://www.spotify.com/ke-en/legal/end-user-agreement/) · [Methodology](METHODOLOGY.md)
