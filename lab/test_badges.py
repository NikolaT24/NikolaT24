"""Offline checks for selecting the workflow run behind a profile badge."""

import io
import unittest
from contextlib import redirect_stderr, redirect_stdout

import check_badges


HEAD = "a" * 40
OLD = "b" * 40


def run(number, **changes):
    return {
        "id": 10 + number, "run_number": number, "head_sha": HEAD,
        "head_branch": "main", "event": "push", "path": ".github/workflows/ci.yml",
        "status": "completed", "conclusion": "success", **changes,
    }


class BadgeTests(unittest.TestCase):
    def test_current_pass_needs_no_previous_run(self):
        runs = [run(1, head_sha=OLD), run(2)]
        self.assertEqual(check_badges.assess("ci.yml", HEAD, runs), ("verified", 12, None))

    def test_missing_run_shows_only_latest_prior_pass(self):
        runs = [run(2, head_sha=OLD), run(3, head_sha=OLD, conclusion="failure"),
                run(1, head_sha=OLD)]
        self.assertEqual(check_badges.assess("ci.yml", HEAD, runs), ("unverified", None, 12))

    def test_newer_result_overrides_same_commit_success(self):
        for result in ("failure", "cancelled"):
            with self.subTest(result=result):
                runs = [run(4, conclusion=result), run(3, id=99), run(1, head_sha=OLD)]
                self.assertEqual(check_badges.assess("ci.yml", HEAD, runs), (result, 14, 11))

    def test_pending_run_does_not_inherit_success(self):
        runs = [run(2), run(3, status="queued", conclusion=None), run(1, head_sha=OLD)]
        self.assertEqual(check_badges.assess("ci.yml", HEAD, runs), ("unverified", 13, 11))

    def test_exclude_unrelated_runs_from_both_slots(self):
        for change in ({"head_branch": "feature"}, {"event": "pull_request"},
                       {"path": ".github/workflows/other-ci.yml"}):
            with self.subTest(change=change):
                runs = [run(1, head_sha=OLD, **change), run(2, **change)]
                self.assertEqual(check_badges.assess("ci.yml", HEAD, runs),
                                 ("unverified", None, None))


class ProfileTests(unittest.TestCase):
    def test_badges_link_to_the_workflow_they_display(self):
        manifest = check_badges.PROFILE.read_text(encoding="utf-8")
        projects = check_badges.workflows(manifest)
        self.assertIn("checks.yml", projects["NikolaT24/AccentMirror"])
        self.assertIn("verify.yml", projects["NikolaT24/Eventy_OOP_Practicum"])
        self.assertIn("verify.yml", projects["NikolaT24/Data-Mining"])
        self.assertIn("ci.yml", projects["NikolaT24/workflow-badge-check"])
        self.assertIn("review-budget.yml", projects["NikolaT24/NikolaT24"])
        mismatch = manifest.replace("checks.yml/badge.svg", "wrong.yml/badge.svg", 1)
        with self.assertRaises(ValueError):
            check_badges.workflows(mismatch)

    def test_bad_response_does_not_hide_other_projects(self):
        def fetch(path):
            if "owner/first/" in path:
                raise OSError("timeout")
            if path.endswith("branches/main"):
                return {"commit": {"sha": HEAD}}
            return {"workflow_runs": [run(1)]}

        projects = {"owner/first": ["ci.yml"], "owner/second": ["ci.yml"]}
        with redirect_stdout(io.StringIO()) as out, redirect_stderr(io.StringIO()) as err:
            self.assertFalse(check_badges.check(projects, fetch))
        self.assertIn("first: unavailable", err.getvalue())
        self.assertIn("https://github.com/owner/second/actions/runs/11", out.getvalue())

    def test_one_history_per_project_and_separate_previous_pass(self):
        responses = {
            "repos/owner/repo/branches/main": {"commit": {"sha": HEAD}},
            "repos/owner/repo/actions/runs?branch=main&event=push&per_page=30": {
                "workflow_runs": [run(1, head_sha=OLD), run(2, path=".github/workflows/docs.yml")]
            },
        }
        projects = {"owner/repo": ["ci.yml", "docs.yml"]}
        with redirect_stdout(io.StringIO()) as out:
            self.assertFalse(check_badges.check(projects, responses.pop))
        self.assertFalse(responses)
        self.assertIn("previous pass  https://github.com/owner/repo/actions/runs/11", out.getvalue())
        self.assertIn("current run    https://github.com/owner/repo/actions/runs/12", out.getvalue())


if __name__ == "__main__":
    unittest.main()
