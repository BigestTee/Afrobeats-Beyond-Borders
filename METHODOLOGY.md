# Research methodology

<!-- site -->
## Research objective

Investigate which artists and songs return to the sampled charts, how credit structure relates to persistence and country reach, and what these patterns can contribute to promotional planning.

## Data Sources and Song Matching

- **Dataset attribution.** Güncel Gürsel Artıktay (2026), *National music charts on YouTube and Spotify, 43 countries, May 2018 to October 2026: weekly chart positions, home country assignments, validation sample and code*, version 1.0.0, Zenodo. This capstone combines and cleans the 2024–2026 Spotify Top 200 files, applies a UK chart-referenced matching shortlist and derives the charts and statistics presented here. The deposit lists CC BY 4.0 for data and documentation and MIT for its code. It separately identifies platform terms as applicable to further redistribution of the chart listings. [Dataset DOI](https://doi.org/10.5281/zenodo.23644526) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [Spotify Terms of Use](https://www.spotify.com/ke-en/legal/end-user-agreement/)
- In the complete local research workspace, the Spotify Top 200 export is stored in `data/spotify_top200_cleaned.csv`. Coverage uses `week_end`, `cc`, `rank` and `track_id`. The credit audit reads `artists` and `artist_uris` for the matched IDs. The original inspection note and dictionary are in `data/`. [Spotify Charts](https://charts.spotify.com/)
- `data/validated_catalogue.csv` exports `normalized_title`, `artists`, `display_title`, `spotify_track_ids` and the version-review flag from `4. Matched Songs`. The original study screened 250 Spotify tracks using 2,900 entries from 145 weekly UK chart pages. UK chart membership provides a genre-chart signal for this shortlist. [Official UK Afrobeats Chart](https://www.officialcharts.com/charts/afrobeats-chart/)
- `data/validated_balanced_observations.csv` exports `normalized_title`, `shortlist_artists`, `cc`, `week_end` and `best_rank` from `Raw - Balanced Date Observ`. This validated workbook sheet supplies the analytical ranks. The broader Spotify file supplies the coverage denominator and a metadata cross-check.
- The workbook cites IFPI’s 2025 and 2026 industry reports for wider recorded-music context. Their figures are outside the analytical calculations. [IFPI 2025 report release](https://www.ifpi.org/ifpi-amidst-highly-competitive-market-global-recorded-music-revenues-grew-4-8-in-2024/) · [IFPI 2026 report release](https://www.ifpi.org/global-music-report-2026-global-recorded-music-revenues-grow-6.4-as-record-companies-drive-innovation/)

## Data Availability

The application uses derived totals, month-level appearance counts, country-level totals and research statistics. The source exports, workbooks, track IDs, stream counts, exact artist or song appearance dates, and individual ranks are kept outside the published repository. The app does not publish per-entity best ranks because a single-date, single-country observation can make that summary equivalent to an underlying chart rank. The aggregate first-versus-best comparison remains available.

## Data Cleaning and Preparation

Dates use ISO calendar format and ranks must be integers from 1 to 200. An eligible date has all 38 chart codes and 200 unique rank positions for each chart. The 37 eligible dates span 4 January 2024 to 8 October 2026. Analyses use the 37 country charts in those snapshots. Global appears only in coverage.

A row represents one validated normalized title and artist credit set in one chart on one date. Title and credit keys use Unicode NFKC, case folding and normalized whitespace. Credit sets are compared without order for matching. Pipes delimit credited acts. Commas and ampersands within act names stay intact. The original workbook groups alternative Spotify IDs. In the event of repeated song–country–date rows, the analysis keeps the best rank. The supplied panel has zero repeated keys. Some merged IDs still require recording-version review.

The Spotify export has 43 rows with a missing artist label. They contribute to chart coverage where rank, market, date and track ID are valid. All 68 matched IDs have consistent labels and matching artist URI counts in the export. Artist totals count each credited act once per country and date, including when multiple songs appear. A duo billed under one Spotify artist entity counts as one credit.

## Analytical Methods and Calculations

| Section | Calculation and denominator |
| --- | --- |
| Artist persistence | Distinct dates with any country appearance divided by all 37 eligible dates. A date counts once per artist. |
| Credit comparison | Compare one-credit and multiple-credit songs using group medians. Country reach counts distinct country chart codes. A separate view excludes Nigeria as a fixed comparison market. |
| Lifecycle | First and last dates, minimum rank and distinct date count per song. The lifecycle chart groups distinct appearance dates by month. |
| Country reach and concentration | Count distinct country charts and tally songs in 1, 2, 3 or 4+ countries. The HHI uses the sum of squared shares of distinct country–date appearances. Each share divides a country’s appearance-date count by the entity’s total country–date count. An HHI of 1 indicates visibility in one country. |
| Persistence versus reach | Group songs into 1, 2–5, 6–10 and 11+ observed dates and report the mean country count and group size. The rank correlation uses all 57 song credits. Spearman’s rho is Pearson correlation on the ranks, using average ranks for ties. The observed coefficient of 0.64 measures association and is not a success rate. |
| First versus best observed rank | Within a song–country pair, subtract the best observed rank from the first observed rank. Require at least two observed dates. A positive difference indicates improvement. Group counts are divided by all 133 eligible pairs. Lower numerical rank indicates stronger performance. |
| Opportunity explorer | Restrict the same date, reach and HHI calculations to the selected song or artist. The country bars count distinct observed dates. |

## Research Limitations

A first or last observation is a sampling boundary. The dates are unevenly spaced. Absence from a sampled Top 200 does not establish how many listeners a release had or whether it appeared between snapshots. No missing rank or absent date is imputed. All 939 workbook ranks were reproduced from the minimum Spotify rank across the matched IDs in the corresponding chart and date.

The sample reflects a UK chart-referenced shortlist and coincides with different release ages, artist profiles and chart opportunities. Credit differences and correlations do not identify causal effects. Country chart visibility is not a measure of all listeners, total revenue, the entire Afrobeats industry, promotion effectiveness or commercial demand. Reach refers to country charts and includes domestic chart evidence. Artists’ individual home markets were not independently coded.

## Historical references and image credits

Historical claims link to their sources on the History page, including the Recording Academy, Official Charts, the Smithsonian, the Nigerian Copyright Commission, the BFI and Universal Music Group. Historical profiles and statistical estimates use separate selection criteria.

The History page credits each displayed photograph beside the image. The licence records are in `assets/history_portraits.json`. The homepage artwork is an original illustration generated for this project with OpenAI image generation. It shows a fictional artist. The Afrobeat Queens profile remains text-only because a verified historical photograph with reusable rights could not be established.

## Industry case studies and Solutions imagery

The four case studies use external chart or awards records. They illustrate ways artists can work across music scenes. They contribute no observations to the statistical summaries. The evidence and licence links are listed on Solutions and under References.

Studio images on Solutions illustrate the recording process and do not depict the featured collaborations. Credits for new photographs are recorded in `assets/editorial_media.json`.

## How to Reproduce This Study

In the complete local academic workspace, run `python -m src.editorial_research` from the project root. To regenerate the two CSV inputs, run `python -m src.export_editorial_data PATH_TO_ORIGINAL_FINAL_WORKBOOK`. Use the original final workbook as the source for both extracts.
