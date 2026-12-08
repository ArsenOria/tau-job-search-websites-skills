"""Regression checks for the two portable job-search skills."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parents[1]
PICKER = ROOT / "skills/job-board-picker/scripts/pick_job_boards.py"
LINKS = ROOT / "skills/multi-board-search-links/scripts/build_search_links.py"
EXAMPLES = ROOT / "examples"
EXAMPLE_PROFILE = json.loads((EXAMPLES / "search-profile.json").read_text(encoding="utf-8"))


def run(script, path, *flags):
    return subprocess.run(
        [sys.executable, "-B", str(script), str(path), *flags],
        capture_output=True,
        check=False,
    )


class JobWebsiteTests(unittest.TestCase):
    def run_brief(self, script, brief, *flags):
        with tempfile.TemporaryDirectory() as work:
            path = Path(work) / "brief.json"
            path.write_text(json.dumps(brief, ensure_ascii=False), encoding="utf-8")
            return run(script, path, *flags)

    def test_examples_are_exact_and_compose(self):
        for script, source, expected, flags in (
            (PICKER, "search-profile.json", "job-board-shortlist.md", ()),
            (PICKER, "search-profile.json", "selected-boards.json", ("--format", "json")),
            (LINKS, "selected-boards.json", "multi-board-links.md", ()),
        ):
            with self.subTest(expected=expected):
                proc = run(script, EXAMPLES / source, *flags)
                self.assertEqual(proc.returncode, 0, proc.stderr)
                self.assertEqual(proc.stdout, (EXAMPLES / expected).read_bytes())

    def test_portable_catalogs_match(self):
        left = PICKER.parents[1] / "references/boards.json"
        right = LINKS.parents[1] / "references/boards.json"
        self.assertEqual(left.read_bytes(), right.read_bytes())

    def test_local_and_remote_axes(self):
        for country, mode, wanted, absent in (
            ("CA", "hybrid", {"job-bank"}, {"dice", "usajobs", "glassdoor", "working-nomads"}),
            ("UK", "onsite", {"reed", "find-a-job"}, {"dice", "usajobs", "job-bank", "working-nomads"}),
            ("DE", "remote", {"working-nomads"}, {"dice", "reed", "job-bank"}),
            ("DE", "onsite", {"linkedin", "indeed"}, {"dice", "working-nomads", "reed"}),
        ):
            with self.subTest(country=country, mode=mode):
                brief = dict(EXAMPLE_PROFILE, country=country, work_mode=mode, location="")
                proc = self.run_brief(PICKER, brief, "--format", "json")
                self.assertEqual(proc.returncode, 0, proc.stderr)
                data = json.loads(proc.stdout)
                boards = set(data["boards"])
                self.assertLessEqual(4, len(boards))
                self.assertLessEqual(len(boards), 6)
                self.assertTrue(wanted <= boards)
                self.assertFalse(absent & boards)
                self.assertEqual(data["country"], "GB" if country == "UK" else country)

    def test_field_and_level_select_specialists(self):
        expert = dict(EXAMPLE_PROFILE, field="finance", level="executive", work_mode="onsite")
        proc = self.run_brief(PICKER, expert, "--format", "json")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        boards = json.loads(proc.stdout)["boards"]
        self.assertIn("experteer", boards)
        self.assertNotIn("dice", boards)
        student = dict(expert, field="public-service", level="internship")
        proc = self.run_brief(PICKER, student, "--format", "json")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        boards = json.loads(proc.stdout)["boards"]
        self.assertEqual(boards[0], "usajobs")
        self.assertNotIn("experteer", boards)

    def test_filters_are_explicit_and_search_keys_dedupe(self):
        brief = {"role": "Data Analyst", "country": "US", "location": "Chicago, IL",
                 "boards": ["linkedin", "indeed", "glassdoor", "working-nomads", "LinkedIn"]}
        proc = self.run_brief(LINKS, brief)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        report = proc.stdout.decode()
        self.assertEqual(report.count("| LinkedIn Jobs |"), 1)
        self.assertIn("sc.keyword=Data%20Analyst) | Role only |", report)
        self.assertIn("remote-jobs-by-location) | Browse |", report)
        self.assertIn("q=Data%20Analyst&l=Chicago%2C%20IL) | Role + location |", report)
        self.assertNotIn("locId=", report)
        rows = [line for line in report.splitlines() if "| [Open " in line]
        self.assertEqual(len({line.split("|")[-2].strip() for line in rows}), 4)

    def test_exact_verified_city_and_manual_city_fallback(self):
        brief = {"role": "Data Analyst", "country": "CA", "location": "Toronto",
                 "boards": ["job-bank", "indeed", "dice"]}
        proc = self.run_brief(LINKS, brief)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        report = proc.stdout.decode()
        self.assertIn("locationparam=22437&locationstring=Toronto%2C%20ON) | Role + location", report)
        self.assertIn("ca.indeed.com/jobs?q=Data%20Analyst&l=Toronto", report)
        self.assertIn("| Dice | — | Outside catalog markets |", report)
        proc = self.run_brief(LINKS, dict(brief, location="Vancouver"))
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn(b"searchstring=Data%20Analyst) | Role only", proc.stdout)
        self.assertNotIn(b"locationparam=", proc.stdout)

    def test_unknown_market_falls_back_without_fabricating_country_host(self):
        brief = {"role": "Analyste", "country": "FR", "boards": ["linkedin", "indeed", "wellfound"]}
        proc = self.run_brief(LINKS, brief)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        report = proc.stdout.decode()
        self.assertIn("keywords=Analyste) | Role only", report)
        self.assertIn("indeed.com/worldwide) | Browse", report)
        self.assertIn("wellfound.com/jobs) | Browse", report)

    def test_unicode_and_delimiters_stay_in_one_table_cell_and_query_value(self):
        brief = {"role": "R&D | ingénieur [C++]", "country": "FR", "location": "Île-de-France",
                 "boards": ["linkedin"]}
        proc = self.run_brief(LINKS, brief)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        report = proc.stdout.decode()
        self.assertIn("R&amp;D &#124; ingénieur &#91;C++&#93;", report)
        row = next(line for line in report.splitlines() if line.startswith("| LinkedIn Jobs |"))
        url = row.split("](", 1)[1].split(")", 1)[0]
        self.assertEqual(parse_qs(urlsplit(url).query), {
            "keywords": [brief["role"]], "location": [brief["location"]],
        })

    def test_bad_inputs_produce_diagnostics_without_tracebacks(self):
        for script, brief, fragment in (
            (PICKER, [], b"JSON object"),
            (PICKER, dict(EXAMPLE_PROFILE, field=""), b"field"),
            (PICKER, dict(EXAMPLE_PROFILE, work_mode="sometimes"), b"work_mode"),
            (PICKER, dict(EXAMPLE_PROFILE, role="Data\nAnalyst"), b"single-line"),
            (LINKS, {"role": "Data Analyst", "country": "CA", "boards": []}, b"nonempty array"),
            (LINKS, {"role": "Data Analyst", "country": "CA", "boards": ["fake"]}, b"unknown board ID"),
            (LINKS, {"role": "Data Analyst", "country": "CA", "boards": [42]}, b"single-line"),
        ):
            with self.subTest(fragment=fragment, brief=brief):
                proc = self.run_brief(script, brief)
                self.assertEqual(proc.returncode, 2)
                self.assertIn(fragment, proc.stderr)
                self.assertNotIn(b"Traceback", proc.stderr)


if __name__ == "__main__":
    unittest.main()
