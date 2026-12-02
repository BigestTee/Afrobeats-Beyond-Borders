import json
import unittest

from streamlit.testing.v1 import AppTest

from src.submission_data import DATA, ROOT, read_summary


class SubmissionTest(unittest.TestCase):
    def test_disclosure_boundary(self):
        files = list(DATA.iterdir())
        self.assertEqual([p.name for p in files], ["submission_summary.json"])
        payload = json.loads(files[0].read_text(encoding="utf8"))
        self.assertEqual(set(payload), {"coverage", "artists", "tracks", "artist_markets", "track_markets", "monthly", "outcomes"})
        self.assertTrue(all(set(row) == {"track", "month", "dates"} for row in payload["monthly"]))
        self.assertTrue(all(set(row) == {"track", "cc", "dates", "share"} for row in payload["track_markets"]))
        for entity in ("artists", "tracks"):
            for row in payload[entity]:
                self.assertNotIn("best", row)
                self.assertRegex(row["first"], r"^\d{4}-\d{2}$")
                self.assertRegex(row["last"], r"^\d{4}-\d{2}$")

    def test_frozen_results(self):
        result = read_summary()
        tracks = result["tracks"]
        self.assertEqual(len(tracks), 57)
        self.assertEqual(result["coverage"]["catalogue_ids"], 68)
        self.assertEqual(result["coverage"]["raw_panel_rows"], 939)
        self.assertEqual(result["coverage"]["eligible_dates"], 37)
        self.assertEqual(str(result["coverage"]["last"].date()), "2026-10-15")
        self.assertEqual(result["outcomes"].Pairs.tolist(), [72, 61])
        self.assertEqual(tracks.countries.eq(1).sum(), 36)
        self.assertAlmostEqual(tracks.dates.rank().corr(tracks.countries.rank()), .64134, places=5)
        self.assertTrue(result["monthly"].groupby("track").dates.sum().eq(tracks.dates).all())

    def test_references_are_editorial_and_collapsed(self):
        app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=45).run()
        app.segmented_control(key="page").set_value("References").run()
        self.assertFalse(app.exception)
        self.assertEqual([panel.label for panel in app.expander], [
            "Data Sources & Selection", "Data Availability", "Research Methodology",
            "Research Limitations", "Editorial Sources & Image Credits",
        ])
        self.assertTrue(all(not panel.proto.expanded for panel in app.expander))
        copy = "\n".join(block.value for block in app.markdown)
        self.assertIn("Güncel Gürsel Artıktay", copy)
        self.assertIn("| Method | Purpose |", copy)
        for internal in (".csv", "week_end", "Raw - Balanced Date Observ", "python -m", "How to Reproduce This Study"):
            self.assertNotIn(internal, copy)

    def test_pages_and_interactions(self):
        app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=45).run()
        self.assertFalse(app.exception)
        app.button[0].click().run()
        self.assertEqual(app.segmented_control(key="page").value, "Analysis")
        self.assertFalse(app.exception)
        self.assertEqual(len(app.get("plotly_chart")), 6)
        for measure, count in (("Countries reached", 6), ("Countries outside Nigeria", 5), ("Observed dates", 6)):
            app.radio[0].set_value(measure).run()
            self.assertFalse(app.exception)
            self.assertEqual(len(app.get("plotly_chart")), count)
        for title, count, insight in (
            ("Formation", 1, "Limited observed visibility"),
            ("Me & U", 23, "Intermittent observed visibility. Appearances were recorded in 21 of the 34 months"),
            ("Sexy Nana", 6, "Sustained recurring visibility in the sample. Appearances were recorded in 6 of the 6 months"),
            ("SPIDER", 31, "Sustained recurring visibility in the sample. Appearances were recorded in 29 of the 29 months"),
        ):
            widget = app.selectbox(key="lifecycle-song")
            song = next(option for option in widget.options if option.startswith(title))
            widget.select(song).run()
            self.assertFalse(app.exception)
            dates = f"{count} sampled date" + ("s" if count != 1 else "")
            self.assertTrue(any(song in m.value and dates in m.value for m in app.markdown))
            self.assertTrue(any(insight in m.value for m in app.markdown))
            self.assertEqual(sum("do not establish continuous chart presence" in c.value for c in app.caption), 1)
        app.selectbox(key="explorer-Artist").select("Blaqbonez").run()
        self.assertEqual([m.value for m in app.metric], ["1", "1", "1"])
        app.radio[1].set_value("Song credit").run()
        app.selectbox(key="explorer-Song credit").select(song).run()
        self.assertEqual(app.metric[0].value, "31")
        for name in ("History", "Solutions", "References", "Home"):
            app.segmented_control(key="page").set_value(name).run()
            self.assertFalse(app.exception, name)
            self.assertFalse(app.warning, name)
