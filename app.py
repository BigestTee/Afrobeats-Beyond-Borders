"""Afrobeats Beyond Borders, a research publication built with Streamlit."""
import base64
import json

import pandas as pd
import plotly.express as px
import streamlit as st

from src.submission_data import DATA, ROOT, read_summary
from src.editorial_history import CHAPTERS, CONTEMPORARY
from src.editorial_cases import CASE_STUDIES
from src.editorial_display import reach_counts, recurrence_groups

ASSETS = ROOT / "assets"
PAGES = ["Home", "History", "Analysis", "Solutions", "References"]
COLORS = ["#BF9CFF", "#74DEDE", "#EDC77F"]
COUNTRY_LABELS = dict(zip(
    "ar at au be br ca ch cl co cz de dk ee es fi fr gb ie is it jp kr lu mx ng nl no nz pe pl pt ro se tr ua us za".split(),
    "Argentina|Austria|Australia|Belgium|Brazil|Canada|Switzerland|Chile|Colombia|Czechia|Germany|Denmark|Estonia|Spain|Finland|France|United Kingdom|Ireland|Iceland|Italy|Japan|South Korea|Luxembourg|Mexico|Nigeria|Netherlands|Norway|New Zealand|Peru|Poland|Portugal|Romania|Sweden|Türkiye|Ukraine|United States|South Africa".split("|"),
))
STYLE = """
<style>
.block-container {max-width: 1320px; padding-top: 2.75rem; padding-bottom: 4rem;}
.masthead {display:flex; justify-content:space-between; gap:1.5rem; flex-wrap:wrap;
  margin-bottom:1rem; padding:0 0 1rem; border-bottom:1px solid #494052; color:#e9d9ff;
  font-size:.8rem; font-weight:700; letter-spacing:.15em;}
.hero {display:grid; grid-template-columns: 1fr 1fr; align-items:stretch;
  overflow:hidden; background:#1a1423; border:1px solid #554165;}
.hero-copy {align-self:center; padding:clamp(1.3rem,4vw,4rem);}
.hero-media {position:relative; margin:0; min-height:430px;}
.hero-media img {position:absolute; width:100%; height:100%; object-fit:contain; object-position:center;}
.hero-media {background:#100e18;}
[data-testid="stDeployButton"], .stAppDeployButton {display:none;}
[data-testid="stCaptionContainer"] {color:#e0d7e8;}
.dataset-card {height:100%; padding:1.25rem 1.45rem; background:#20192b; border-top:2px solid #bf9cff;}
.dataset-card h2 {font-size:1.4rem; padding-top:0;}
.dataset-card strong {color:#d8bfff;}
.hero h1, .page-title {font-family:Georgia,serif; font-weight:700; line-height:.98; padding:0;
  margin:0 0 1rem; font-size:clamp(2.35rem,7.4vw,7rem); letter-spacing:-.055em;}
.hero h1 {max-width:9em; font-size:clamp(2.35rem,5.1vw,5.7rem); overflow-wrap:normal;}
.hero p {max-width:39rem; color:#fff; font-size:clamp(1rem,1.7vw,1.25rem);}
.hero .subtitle {color:#edd7a8; font-weight:700;}
.page-label {color:#79dddd; text-transform:uppercase; letter-spacing:.15em; font-size:.8rem;
  font-weight:700; margin-bottom:1rem;}
.section-number {color:#c3a2ff; font: clamp(3rem,7vw,6rem)/1 Georgia,serif; margin-bottom:.4rem;}
div[data-testid="stRadio"] [role="radiogroup"] {gap:.5rem 1.2rem; flex-wrap:wrap;}
.st-key-page button {font-weight:650; padding-inline:clamp(.45rem,1.6vw,1.2rem);}
.st-key-explore-research button,
.st-key-explore-research button p {color:#171022;}
div[class*="st-key-portrait-"] img {height:clamp(190px,23vw,290px); object-fit:contain; object-position:center; background:#17141c;}
.solution-stat {display:grid; gap:.5rem; align-content:center; min-height:180px; padding:clamp(1.25rem,4vw,2.6rem);
  background:#20192b; border-left:3px solid #bf9cff;}
.solution-stat strong {color:#d8bfff; font:clamp(2.8rem,7vw,5.25rem)/1 Georgia,serif;}
.solution-stat span {color:#f7f3fa; font-weight:600;}
h2 {font-family:Georgia,serif;}
@media(max-width:760px) {
  .block-container {padding-top:2.5rem;}
  .hero {grid-template-columns:1fr;}
  .hero-media {min-height:0; aspect-ratio:4/5; max-height:400px;}
  .hero h1 {font-size:clamp(2rem,9.5vw,4.2rem);}
}
</style>
"""


@st.cache_data(show_spinner="Checking the chart sample…")
def load_research(file_versions):
    return read_summary()


@st.cache_data
def studio_image():
    return base64.b64encode((ASSETS / "editorial" / "studio-hero.png").read_bytes()).decode("ascii")


def page_title(label, title):
    st.markdown(f'<div class="page-label">{label}</div><h1 class="page-title">{title}</h1>', unsafe_allow_html=True)


def go_to_analysis():
    st.session_state["page"] = "Analysis"


def dataset_card(title, period, details):
    items = "".join(f"<li><strong>{value}</strong> {label}</li>" for value, label in details)
    st.markdown(f'<section class="dataset-card"><h2>{title}</h2><p>{period}</p><ul>{items}</ul></section>',
                unsafe_allow_html=True)


def coverage_period(first, last):
    return " to ".join(f"{date.day} {date:%B %Y}" for date in (first, last))


def home(result):
    st.markdown(f"""
    <section class="hero">
    <div class="hero-copy">
      <div class="page-label">Music industry research</div>
      <h1>AFROBEATS BEYOND BORDERS</h1>
      <p class="subtitle">From African Roots to Global Recognition.</p>
      <p>A data-driven exploration of Afrobeats’ international chart visibility, artist development and opportunities for emerging African talent.</p>
    </div>
    <figure class="hero-media"><img src="data:image/png;base64,{studio_image()}" alt="Illustration of a Black African vocalist recording in a purple and teal studio"></figure>
    </section>
    """, unsafe_allow_html=True)
    st.button("Explore the Research", key="explore-research", type="primary", on_click=go_to_analysis)
    st.header("About the Research")
    st.write("What patterns of chart persistence, collaboration and international market diversification can inform promotional strategies for emerging Afrobeats artists?")
    for col, (title, detail) in zip(st.columns(3), [
        ("Data Analysis", "Follow the staying power, market reach and chart trajectories of matched songs and their credited artists."),
        ("Research Methodology", "Compare the same set of country charts across eligible snapshots and trace each result to its source."),
        ("Action-Oriented Solutions", "Use observed chart patterns to design small promotional tests and choose what to measure."),
    ]):
        col.subheader(title)
        col.write(detail)
    st.header("Why This Research Matters")
    st.write("A chart appearance can open a promotional window. Knowing how often a song returns and where it travels helps artists decide whether to sustain momentum in an established market or test a new audience.")
    if result:
        c = result["coverage"]
        left, right = st.columns(2)
        with left:
            dataset_card("Full Spotify export", "All chart records in the source export", [
                (f"{c['spotify_rows']:,}", "chart records"), (c["spotify_dates"], "sampled dates")])
        with right:
            dataset_card("Validated study", "Matched records used in this research", [
                (c["catalogue"], "song credits"), (result["coverage"]["eligible_dates"], "comparable sampled dates")])


def history():
    portraits = {p["name"]: p for p in portrait_credits()}
    page_title("History", "BEFORE THE WORLD<br>WAS LISTENING")
    st.write("Afrobeat is the singular style associated with Fela Kuti and Tony Allen, shaped by highlife, jazz and layered rhythms. Afrobeats is a broader term for contemporary West African and diaspora pop, with influences that include hip-hop, R&B and dancehall. [Recording Academy](https://www.grammy.com/news/afrobeats-evolution-wizkid-rema-wande-coal-olamide-asake/)")
    for era, title, profiles in CHAPTERS:
        st.divider()
        st.caption(era)
        st.header(title)
        render_profiles(profiles, portraits)
    st.divider()
    page_title("Contemporary artists", "FROM AFRICA<br>TO THE WORLD")
    render_profiles(CONTEMPORARY, portraits)


def portrait_credits():
    return json.loads((ASSETS / "history_portraits.json").read_text(encoding="utf-8"))


def photo_credit(photo):
    return f"[{photo['photo_author']}]({photo['photo_source']}) · [{photo['photo_license']}]({photo['license_url']})"


def render_profiles(profiles, portraits):
    for start in range(0, len(profiles), 3):
        for col, (name, description, source) in zip(st.columns(min(3, len(profiles) - start)), profiles[start:start + 3]):
            with col:
                photo = portraits.get(name)
                if photo:
                    with st.container(key=f"portrait-{photo['image']}"):
                        st.image(str(ASSETS / "afrobeats_legends" / photo["image"]), width="stretch",
                                 alt=f"Archival photograph of {name}")
                st.subheader(name)
                if photo:
                    st.caption(photo_credit(photo))
                st.write(description)
                st.markdown(f"[Historical source]({source})")


def chart(fig, key, height=360, *, alt):
    fig.update_layout(
        template="plotly_dark", paper_bgcolor="#1B1822", plot_bgcolor="#1B1822",
        font={"color": "#F7F3FA", "size": 13}, height=height,
        margin={"l": 15, "r": 22, "t": 30, "b": 20},
        legend={"orientation": "h", "y": 1.09, "font": {"size": 11}},
    )
    fig.update_xaxes(gridcolor="#42394C", automargin=True)
    fig.update_yaxes(gridcolor="#42394C", automargin=True)
    st.plotly_chart(fig, key=key, config={"displayModeBar": False}, alt=alt)


def section(number, question, method, finding, implication):
    st.divider()
    st.markdown(f'<div class="section-number">{number:02}</div>', unsafe_allow_html=True)
    st.header(question)
    left, right = st.columns([1.45, 1] if number % 2 else [1, 1.45], gap="large")
    plot, copy = (left, right) if number % 2 else (right, left)
    with copy:
        st.markdown("**How it was measured**")
        st.write(method)
        st.markdown("**Finding**")
        st.write(finding)
        st.markdown("**Research Insight**")
        st.write(implication)
    return plot


def values_table(data, label="View chart data"):
    with st.expander(label):
        st.table(data, hide_index=True)


def horizontal_bars(data, x, y, color=COLORS[0], labels=None, hover=()):
    fig = px.bar(data, x=x, y=y, orientation="h", hover_data=list(hover), color_discrete_sequence=[color])
    maximum = max(float(data[x].max()), 1)
    fig.update_traces(text=labels if labels is not None else data[x], textposition="outside", cliponaxis=False, width=.56)
    fig.update_xaxes(range=[0, maximum * 1.43], tickformat="d")
    fig.update_yaxes(autorange="reversed", title=None)
    return fig


def lifecycle_insight(monthly_dates):
    """Describe recurrence within the inclusive first-to-last observed month span."""
    active_months = int(monthly_dates.gt(0).sum())
    span = len(monthly_dates)
    if active_months == 1:
        dates = int(monthly_dates.sum())
        return f"Limited observed visibility. The song appeared on {quantified(dates, 'sampled date')} in a single month."

    coverage = f"Appearances were recorded in {active_months} of the {span} months from first to last observation."
    peak = f"In its busiest month, the song appeared on {quantified(int(monthly_dates.max()), 'sampled date')}."
    if active_months >= 3 and active_months * 3 >= span * 2:
        return f"Sustained recurring visibility in the sample. {coverage} {peak}"
    if active_months < span:
        return f"Intermittent observed visibility. {coverage} {peak}"
    return f"Limited observed span. The song recorded appearances in two adjacent months. {peak}"


def analysis(result):
    page_title("Analysis", "HOW CHART<br>VISIBILITY LASTS")
    sample_dates = result["coverage"]["eligible_dates"]
    st.write(f"The study follows matched songs across {sample_dates} comparable Spotify snapshots. Each includes the same country charts. Global appears separately in References.")
    artists, tracks = result["artists"], result["tracks"]
    leaders = artists.nlargest(12, "dates").reset_index()
    leader = leaders.iloc[0]
    with section(1, "Which artists return most often?",
                 "Each bar counts distinct dates with at least one country appearance. Multiple songs or countries on the same date count once for an artist.",
                 f"{leader.artist} appeared on {leader.dates} of {sample_dates} sampled dates ({leader.share:.0%}). The snapshots are unevenly spaced, so these appearances do not establish {sample_dates} consecutive weeks.",
                 f"Among the {len(leaders)} artists shown, the observed totals range from {leaders.dates.min()} to {leader.dates} dates, showing variation even within the most frequently observed group."):
        data = leaders.rename(columns={"artist": "Artist", "dates": "Observed dates", "share": "Share of eligible dates"})
        fig = horizontal_bars(data, "Observed dates", "Artist")
        fig.update_traces(customdata=data[["Share of eligible dates"]], hovertemplate="%{y}<br>%{x} sampled dates<br>%{customdata[0]:.1%} of eligible dates<extra></extra>")
        chart(fig, "persistence", 440, alt=f"{leader.artist} leads the 12 artists shown with {leader.dates} sampled dates.")
        values_table(data[["Artist", "Observed dates", "Share of eligible dates"]].assign(
            **{"Share of eligible dates": data["Share of eligible dates"].map("{:.1%}".format)}
        ))

    measures = {"Observed dates": "dates", "Countries reached": "countries", "Countries outside Nigeria": "outside_nigeria"}
    group = tracks.groupby("credit_type")[list(measures.values())].agg(["size", "median"])
    measure = st.session_state.get("credit-measure", "Observed dates")
    field = measures[measure]
    medians = pd.DataFrame({
        "Billing": group.index, "Median": group[field]["median"].to_numpy(),
        "Songs": group[field]["size"].to_numpy(),
    }).iloc[::-1]
    single, multiple = medians.Median
    if field == "dates":
        finding = f"Songs with one artist credit had a median of {single:g} sampled dates. Songs with multiple artist credits had a median of {multiple:g}."
        implication = "The typical song in the multiple-credit group appeared on one more sampled date. Release timing and catalogue differences could also contribute to the gap."
    elif field == "countries":
        finding = f"Both billing groups reached the same median of {single:g} country."
        implication = "The typical song in either group charted in one country. Equal medians can still leave differences in reach between individual songs."
    else:
        finding = f"Both billing groups had a median of {single:g} countries outside Nigeria. Individual songs could still reach other markets."
        implication = "Nigeria is a fixed comparison market. The analysis did not independently code artist nationalities or home markets."
    with section(2, "Do collaborations help songs reach more markets?",
                 f"The chart compares the middle value in each group. Spotify metadata verified artist credits for all {result['coverage']['verified_ids']} matched IDs. A band billed under one name counts as one artist credit.",
                 finding, implication):
        st.radio("Compare by", list(measures), horizontal=True, key="credit-measure")
        if medians.Median.eq(0).all():
            st.table(medians, hide_index=True)
            st.caption("The median is zero for both groups.")
        else:
            fig = px.bar(medians, x="Billing", y="Median", color="Billing", text="Median",
                         color_discrete_map={"One artist credit": COLORS[0], "Multiple artist credits": COLORS[1]},
                         hover_data=["Songs"], barmode="group")
            fig.update_traces(textposition="outside", cliponaxis=False, width=.52)
            fig.update_xaxes(title=None, tickmode="array", tickvals=medians.Billing,
                            ticktext=[f"{name.split(' artist')[0]} credit<br>{n} songs" for name, n in zip(medians.Billing, medians.Songs)])
            fig.update_yaxes(title=f"Median · {measure.lower()}", range=[0, max(1.5, medians.Median.max() * 1.25)], tick0=0, dtick=1, tickformat="d")
            chart(fig, "credits", alt=f"Median {measure.lower()} by billing group. One credit: {single:g}. Multiple credits: {multiple:g}.")
            values_table(medians)

    track_options = tracks.sort_values("dates", ascending=False).index
    track = st.session_state.get("lifecycle-song", track_options[0])
    summary = tracks.loc[track]
    monthly = result["monthly"]
    points = monthly.loc[monthly.track.eq(track), ["month", "dates"]].copy()
    points["month"] = pd.to_datetime(points.month, format="%Y-%m")
    points = points.set_index("month").reindex(
        pd.date_range(points.month.min(), points.month.max(), freq="MS", name="month"),
        fill_value=0,
    ).reset_index()
    with section(3, "How long does a song remain visible?",
                 "Each bar represents the number of sampled dates on which the selected song appeared on a country chart during that month.",
                 f"{track} appeared on {quantified(summary.dates, 'sampled date')}. First observed month: {summary['first']:%B %Y}. Last observed month: {summary['last']:%B %Y}.",
                 lifecycle_insight(points.dates)):
        st.selectbox("Song credit for the lifecycle", track_options, key="lifecycle-song")
        fig = px.bar(points, x="month", y="dates", color_discrete_sequence=COLORS,
                     labels={"month": "Month", "dates": "Sampled dates with appearances"})
        fig.update_yaxes(dtick=1)
        chart(fig, "lifecycle", alt=f"Monthly counts of sampled chart appearances for {track}.")
        st.caption("Chart dates are unevenly sampled. Months without recorded appearances may lack observations, and recurring appearances do not establish continuous chart presence.")
        values_table(points.assign(month=points.month.dt.strftime("%b %Y")).rename(columns={
            "month": "Month", "dates": "Sampled dates with appearances"}))

    bands = reach_counts(tracks)
    bands["Share"] = bands.Songs / len(tracks)
    concentrated = int(bands.Songs.iloc[0])
    with section(4, "How widely do songs travel?",
                 "Count the distinct country charts on which each song appeared, then tally songs in four reach groups. The Global chart is separate.",
                 f"{concentrated} of {len(tracks)} songs appeared in just one observed country.",
                 "Single-country visibility was the most common pattern. The songs reaching four or more countries show that a broader footprint was also present in the sample."):
        chart(horizontal_bars(bands, "Songs", "Country reach", labels=[f"{n} ({share:.1%})" for n, share in zip(bands.Songs, bands.Share)]), "concentration",
              alt=f"{concentrated} of {len(tracks)} songs were observed in only one country.")
        values_table(bands.assign(Share=bands.Share.map("{:.1%}".format)))

    rho = tracks.dates.rank().corr(tracks.countries.rank())
    with section(5, "Do recurring songs reach more countries?",
                 "Group songs by how often they appeared and compare average country reach. The chart shows how many songs contribute to each average.",
                 f"Songs with more sampled appearances tended to reach more countries. Spearman’s correlation was {rho:.2f} across {len(tracks)} songs.",
                 "More sampled appearances give a song more opportunities to register in additional countries. The association alone cannot establish whether recurrence drives reach."):
        recurrence = recurrence_groups(tracks)
        fig = horizontal_bars(recurrence, "Average countries", "Observed dates",
                              labels=[f"{avg:.1f} · {n} songs" for avg, n in zip(recurrence["Average countries"], recurrence.Songs)], hover=["Songs"])
        fig.update_xaxes(tickformat=".1f")
        chart(fig, "reach", alt="Average country reach and song counts across four recurrence groups.")
        values_table(recurrence.assign(**{"Average countries": recurrence["Average countries"].map("{:.2f}".format)}))

    outcomes = result["outcomes"]
    pair_count = outcomes.Pairs.sum()
    improved = outcomes.Pairs.iloc[0]
    with section(6, "Can songs improve after their first observed appearance?",
                 "A song–country pair is one song’s observed performance in one country. Compare its first and strongest sampled ranks for pairs with at least two sampled dates.",
                 f"{improved} of {pair_count} pairs ({outcomes.Share.iloc[0]:.1%}) reached a stronger rank later. The first observed rank was already the observed best in the other {outcomes.Pairs.iloc[1]} pairs.",
                 "A first sampled rank can understate a song’s eventual observed peak. A better later rank identifies a change across snapshots, with intervening movement unknown."):
        fig = horizontal_bars(outcomes, "Pairs", "Outcome", labels=[
            f"{count} ({share:.1%})" for count, share in zip(outcomes.Pairs, outcomes.Share)
        ])
        fig.update_traces(marker_color=["#80D9A5", "#A6A8B3"])
        fig.update_xaxes(range=[0, max(outcomes.Pairs) * 1.55])
        fig.update_yaxes(tickmode="array", tickvals=outcomes.Outcome, ticktext=["Improved<br>later", "First rank<br>stayed best"])
        chart(fig, "entry", 235, alt="Counts and percentages of song–country pairs grouped by whether their rank improved later.")
        values_table(outcomes.assign(Share=outcomes.Share.map("{:.1%}".format)))

    st.divider()
    st.markdown('<div class="section-number">07</div>', unsafe_allow_html=True)
    st.header("Artist and Song Opportunity Explorer")
    explorer(result)


def quantified(number, singular):
    return f"{number} {singular if number == 1 else {'country': 'countries'}.get(singular, singular + 's')}"


def explorer(result):
    mode = st.radio("Explore by", ["Artist", "Song credit"], horizontal=True)
    axis, rows, totals = (
        ("artist", result["artist_markets"], result["artists"]) if mode == "Artist"
        else ("track", result["track_markets"], result["tracks"])
    )
    selected = st.selectbox(mode, totals.sort_index().index, index=None, key=f"explorer-{mode}")
    if selected is None:
        st.caption("Choose an artist or song with observed country appearances in the validated panel.")
        return
    summary = totals.loc[selected]
    markets = rows.loc[rows[axis].eq(selected)].sort_values(["dates", "cc"], ascending=[False, True]).copy()
    markets["Country"] = markets.cc.map(COUNTRY_LABELS).fillna(markets.cc.str.upper())
    top = markets.iloc[0]
    st.subheader(selected)
    for column, label, value in zip(st.columns(3), (
        "Observed chart dates", "Country charts reached", "Most dates in one country",
    ), (int(summary.dates), int(summary.countries), int(top.dates))):
        column.metric(label, value)
    left, right = st.columns([1.45, 1], gap="large")
    with left:
        display = markets.rename(columns={"dates": "Observed dates", "share": "Footprint share"})
        fig = horizontal_bars(display, "Observed dates", "Country")
        fig.update_traces(width=.36 if len(display) <= 2 else .55, customdata=display[["Footprint share"]],
                          hovertemplate="%{y}<br>%{x} observed dates<br>%{customdata[0]:.1%} of country–date appearances<extra></extra>")
        fig.update_xaxes(dtick=max(1, int(top.dates) // 6))
        chart(fig, "explorer", max(220, 87 + 29 * len(markets)),
              alt=f"{top.Country} had {quantified(top.dates, 'observed date')} for {selected}.")
        values_table(display[["Country", "Observed dates", "Footprint share"]].assign(
            **{"Footprint share": display["Footprint share"].map("{:.1%}".format)}
        ))
    with right:
        st.subheader("Chart Representation & Insights")
        date_count = "one sampled chart date" if summary.dates == 1 else quantified(summary.dates, "sampled chart date")
        market_scope = f"in {top.Country}" if summary.countries == 1 else f"across {summary.countries} country charts"
        st.write(f"{selected} appeared on {date_count} {market_scope}.")
        st.caption(f"First observed month · {summary['first']:%b %Y} · Last observed month · {summary['last']:%b %Y}")
        with st.expander("Technical details · country concentration"):
            st.write(f"Country concentration (HHI) is {summary.hhi:.2f}. It sums the squared shares of observed country–date appearances. A score of 1 means all appearances were in one country. Lower scores indicate a more spread-out footprint.")




def editorial_media():
    return json.loads((ASSETS / "editorial_media.json").read_text(encoding="utf-8"))


def collaboration_cases(media):
    portraits = {p["name"]: p for p in portrait_credits() + media}
    st.divider()
    st.header("Beyond Borders: The Power of Strategic Collaboration", anchor="cross-border-collaborations")
    st.write("These four case studies draw on chart and award sources outside the analytical sample.")
    st.write("A smaller artist with a complementary audience in another country can be a good fit. For example, an emerging Nigerian artist might explore working with an artist in Kenya, Ghana, Tanzania or South Africa whose sound and listeners complement their own. Agree on who you want to reach, what each partner will contribute and how you’ll check whether the collaboration found new listeners.")
    for case in CASE_STUDIES:
        st.subheader(case["song"])
        st.caption(f"{' · '.join(case['artists'])}  |  {case['scenes']}")
        for cell, name in zip(st.columns(len(case["artists"]), gap="small"), case["artists"]):
            photo = portraits.get(name)
            if photo:
                with cell:
                    directory = "afrobeats_legends" if "folder" not in photo else photo["folder"]
                    with st.container(key=f"portrait-case-{photo['image']}"):
                        st.image(str(ASSETS / directory / photo["image"]), width="stretch",
                                 alt=f"Photograph of {name}")
                    st.caption(f"{name} · {photo_credit(photo)}")
        st.write(case["achievement"])
        st.markdown(f"**What artists can try** · {case['lesson']}")
        st.markdown(" · ".join(f"[{label}]({url})" for label, url in case["sources"]))


def solution_stat(number, label):
    st.markdown(f'<div class="solution-stat"><strong>{number}</strong><span>{label}</span></div>',
                unsafe_allow_html=True)


def solutions(result):
    page_title("Solutions", "THE FUTURE<br>OF AFROBEATS")
    tracks, artists = result["tracks"], result["artists"]
    outcomes = result["outcomes"]
    improved = outcomes.iloc[0]
    pair_count = outcomes.Pairs.sum()
    grouped = tracks.groupby("credit_type").dates.median()
    leader = artists.nlargest(1, "dates").iloc[0]
    rho = tracks.dates.rank().corr(tracks.countries.rank())
    one_country = reach_counts(tracks).Songs.iloc[0]
    multiple, single = grouped["Multiple artist credits"], grouped["One artist credit"]
    photos = {photo["name"]: photo for photo in editorial_media()}
    st.markdown("[Jump to cross-border collaboration case studies](#cross-border-collaborations)")
    recommendations = [
         ("Sustainable Artist Development", f"{leader.dates}/{result['coverage']['eligible_dates']}", f"sampled dates with {leader.name} appearances",
         f"{leader.name} appeared on {leader.dates} of {result['coverage']['eligible_dates']} comparable dates.",
         "Being visible more than once can give listeners time to discover more of your music.",
         "Plan a regular release or content rhythm. Check returning listeners and engagement after each campaign checkpoint.", "Studio vocal session"),
        ("Strategic Collaborations", f"{multiple:g} vs {single:g}", "median sampled dates by artist credit",
         f"Multiple-credit songs had a median of {multiple:g} observed dates compared with {single:g} for one-credit songs. Both reached a median of one country.",
         "A partner’s audience and creative fit matter when choosing what to make together.",
         "Agree on the audience, content and release plan before recording. The [cross-border case studies](#cross-border-collaborations) show different ways to structure that work.", "Studio collaboration"),
        ("International Audience Development", f"{rho:.2f}", "positive association between dates and reach",
         f"Recurrence and country reach were positively associated across {len(tracks)} songs.",
         "A song that keeps charting may reach more places. Check where that actually happened before spending.",
         "Pick one market using listener location and engagement data. Test with a local creator or targeted live clip and compare returning listeners.", None),
        ("Data-Driven Release Planning", f"{improved.Share:.1%}", "of comparable pairs reached a stronger rank later",
         f"{improved.Pairs} of {pair_count} song–country pairs improved after their first observed appearance.",
         "The first chart result can miss momentum that builds later.",
         "Put follow-up checks on the release calendar. Review saves, playlist adds and repeat engagement before deciding whether to extend the campaign.", None),
        ("Market Diversification", f"{one_country}/{len(tracks)}", "songs observed in one country",
         f"{one_country} songs in the validated sample appeared in one observed country.",
         "A strong base in one country gives you a place to build. A second market needs its own evidence.",
         "Keep showing up for your core audience while testing one new market with a limited budget and a clear success measure.", None),
        ("Playlist and Creator Outreach", f"{artists.countries.median():g}", "median countries per artist in the sample",
         f"The median artist appeared in {artists.countries.median():g} countries in the panel.",
         "A focused pitch can speak to a curator’s audience more directly than a broad mailing list.",
         "Make a shortlist of creators and playlists in markets with audience evidence. Personalize each pitch and track replies, adds and follow-up listening.", None),
    ]
    for index, (title, number, label, evidence, interpretation, action, photo_name) in enumerate(recommendations):
        st.divider()
        st.header(title)
        left, right = st.columns([1, 1.35] if index % 2 == 0 else [1.35, 1], gap="large", vertical_alignment="center")
        visual, copy = (left, right) if index % 2 == 0 else (right, left)
        with visual:
            photo = photos.get(photo_name)
            if photo:
                st.image(str(ASSETS / photo["folder"] / photo["image"]), width="stretch", alt=photo["alt"])
                st.caption(f"Illustrative photograph · {photo_credit(photo)}")
            else:
                solution_stat(number, label)
        with copy:
            st.markdown(f"**Evidence** · {evidence}")
            st.markdown(f"**Interpretation** · {interpretation}")
            st.markdown(f"**Proposed action** · {action}")
    collaboration_cases(list(photos.values()))


def references(result):
    page_title("References", "HOW THE<br>STUDY WAS BUILT")
    if result:
        c = result["coverage"]
        st.header("Dataset coverage")
        left, right = st.columns(2, gap="large")
        with left:
            dataset_card("Full Spotify Top 200 export", coverage_period(c["first"], c["last"]), [
                (f"{c['spotify_rows']:,}", "chart records"), (f"{c['spotify_ids']:,}", "Spotify track IDs"),
                (c["spotify_dates"], "sampled dates"), (c["spotify_markets"] - 1, "country charts plus Global")])
        with right:
            dataset_card("Validated analytical sample", coverage_period(c["eligible_first"], c["eligible_last"]), [
                (c["catalogue"], "song credits"), (c["catalogue_ids"], "matched Spotify IDs"),
                (c["eligible_dates"], "comparable sampled dates"), (c["raw_panel_rows"] - c["duplicate_panel_rows"], "validated observations"),
                (c["country_observations"], "country observations"), (c["global_observations"], "separate Global observations")])
    st.subheader("Research objective")
    st.write("Examine chart persistence, artist credits and country reach in a validated Afrobeats sample to inform promotional planning.")
    st.markdown("[Detailed methodology and reproducibility notes on GitHub](https://github.com/BigestTee/Afrobeats-Beyond-Borders/blob/main/METHODOLOGY.md)")

    with st.expander("Data Sources & Selection"):
        st.markdown(
            "**Güncel Gürsel Artıktay (2026).** *National music charts on YouTube and Spotify, "
            "43 countries, May 2018 to October 2026: weekly chart positions, home country assignments, "
            "validation sample and code.* Version 1.0.0, Zenodo. "
            "[Dataset DOI](https://doi.org/10.5281/zenodo.23644526)"
        )
        st.markdown(
            "The study uses the 2024–2026 [Spotify Charts](https://charts.spotify.com/) portion. "
            "It matches a 250-track shortlist to the [Official UK Afrobeats Chart]"
            "(https://www.officialcharts.com/charts/afrobeats-chart/) and compares dates with complete chart coverage. "
            "UK chart inclusion is a selection criterion for this study."
        )
        st.markdown(
            "IFPI’s reports provide industry context. "
            "[2025 report](https://www.ifpi.org/ifpi-amidst-highly-competitive-market-global-recorded-music-revenues-grew-4-8-in-2024/) · "
            "[2026 report](https://www.ifpi.org/global-music-report-2026-global-recorded-music-revenues-grow-6.4-as-record-companies-drive-innovation/)"
        )

    with st.expander("Data Availability"):
        st.markdown(
            "The app uses derived analytical summaries. The original deposit is available on "
            "[Zenodo](https://doi.org/10.5281/zenodo.23644526) under "
            "[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) for data and documentation and MIT for code. "
            "The deposit identifies platform terms for redistribution of chart listings. "
            "[Spotify Terms of Use](https://www.spotify.com/ke-en/legal/end-user-agreement/)"
        )

    with st.expander("Research Methodology"):
        st.markdown("""
| Method | Purpose |
| --- | --- |
| Artist persistence | Count sampled dates on which each artist appeared on a country chart. |
| Artist-credit comparison | Compare median persistence and country reach for one-credit and multiple-credit songs. |
| Song lifecycle | Show monthly counts of sampled dates with a song appearance. |
| Country reach and HHI | Describe the number of countries reached and how concentrated chart appearances were. |
| Recurrence and country reach | Compare country reach across recurrence groups and measure the association with Spearman’s rho. |
| First and best observed rank | Count the eligible song–country pairs that improved after their first sampled appearance. |
| Artist and song explorer | Show the selected artist or song’s country footprint and observed months. |
""")

    with st.expander("Research Limitations"):
        st.write(
            "Chart dates are unevenly sampled. Appearances cannot establish a continuous chart run, "
            "and a missing appearance does not establish an absence of listeners. The UK-referenced shortlist, "
            "different release ages, and uncertain recording-version matches limit generalization. "
            "The study measures chart visibility. It cannot establish causation, audience size, revenue, or campaign effectiveness."
        )

    with st.expander("Editorial Sources & Image Credits"):
        st.markdown(
            "History profiles and Solutions case studies cite their sources beside the relevant text. "
            "The case studies provide context for the research."
        )
        st.write("The homepage artwork is an OpenAI-generated illustration of a fictional vocalist. Studio photographs are illustrative.")
        st.markdown("\n".join(f"- {photo['name']} · {photo_credit(photo)}" for photo in portrait_credits() + editorial_media()))


def main():
    st.set_page_config(page_title="Afrobeats Beyond Borders", page_icon="🎵", layout="wide")
    st.markdown(STYLE, unsafe_allow_html=True)
    st.markdown('<div class="masthead"><span>AFROBEATS BEYOND BORDERS</span><span>RESEARCH PUBLICATION</span></div>', unsafe_allow_html=True)
    page = st.segmented_control("Navigation", PAGES, default="Home", key="page",
                                label_visibility="collapsed", wrap=True) or "Home"
    if page == "History":
        history()
        return
    try:
        result = load_research((DATA / "submission_summary.json").stat().st_mtime_ns)
    except (OSError, ValueError) as error:
        st.warning(f"Research data could not be loaded. {error}")
        result = None
    if page == "Home":
        home(result)
    elif page == "References":
        references(result)
    elif result is not None:
        {"Analysis": analysis, "Solutions": solutions}[page](result)


if __name__ == "__main__":
    main()
