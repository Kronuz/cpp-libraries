"""Tests for requeue_unacquired.py against a fake `gh`: only runs whose every unfinished job was
never acquired are rerun, at most --attempts times, and a dry run reruns nothing.

python3 -m unittest discover -s tools -p 'test_requeue_unacquired.py'
"""

from __future__ import annotations

import contextlib
import io
import json
import unittest
from collections.abc import Sequence
from typing import Any

import nightly_dispatch as nd
import requeue_unacquired as rq

CI = """name: ci
on: [push]
jobs:
  ci:
    uses: Kronuz/cpp-libraries/.github/workflows/cmake.yml@main
"""
UNACQUIRED = "The job was not acquired by Runner of type hosted even after multiple attempts"


class Fake:
    """Canned `gh` answers for repositories, failed runs, their jobs and annotations."""

    def __init__(self) -> None:
        self.calls: list[list[str]] = []
        self.repos: list[dict[str, Any]] = []
        self.runs: dict[str, list[dict[str, Any]]] = {}
        self.jobs: dict[int, list[dict[str, Any]]] = {}
        self.notes: dict[int, list[str]] = {}

    def add_repo(self, name: str, ci: str = CI) -> None:
        self.repos.append(
            {
                "name": name,
                "defaultBranchRef": {"name": "main", "target": {"oid": "a" * 40}},
                "ci": {"text": ci},
            }
        )

    def add_run(
        self, repo: str, run_id: int, jobs: Sequence[tuple[str, str, str]], attempt: int = 1
    ) -> None:
        """jobs: (name, conclusion, annotation) for each job of the run."""
        self.runs.setdefault(repo, []).append({"id": run_id, "run_attempt": attempt})
        self.jobs[run_id] = []
        for i, (name, conclusion, note) in enumerate(jobs):
            job_id = run_id * 100 + i
            self.jobs[run_id].append({"id": job_id, "name": name, "conclusion": conclusion})
            self.notes[job_id] = [note] if note else []

    def __call__(self, args: Sequence[str]) -> str:
        self.calls.append(list(args))
        if args[0] == "run":
            return ""
        path = args[1]
        if path == "graphql":
            nodes = self.repos
            return json.dumps(
                {
                    "data": {
                        "repositoryOwner": {
                            "repositories": {
                                "nodes": nodes,
                                "pageInfo": {"hasNextPage": False, "endCursor": None},
                            }
                        }
                    }
                }
            )
        parts = path.split("?")[0].split("/")
        repo = parts[2]
        if parts[-1] == "runs":
            return json.dumps({"workflow_runs": self.runs.get(repo, [])})
        if parts[-1] == "jobs":
            return json.dumps({"jobs": self.jobs[int(parts[-2])]})
        if parts[-1] == "annotations":
            return json.dumps([{"message": note} for note in self.notes[int(parts[-2])]])
        raise AssertionError(f"unexpected call {args}")

    def reruns(self) -> list[str]:
        return [call[2] for call in self.calls if call[:2] == ["run", "rerun"]]


def run(fake: Fake, *argv: str) -> tuple[int, str]:
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = rq.main(list(argv), nd.Github("Kronuz", fake))
    return code, out.getvalue()


class Requeue(unittest.TestCase):
    def test_a_run_whose_only_unfinished_job_was_never_acquired_is_rerun(self) -> None:
        fake = Fake()
        fake.add_repo("hashes")
        fake.add_run(
            "hashes",
            7,
            [
                ("ci / linux-x86_64-gcc", "success", ""),
                ("ci / macos-arm64", "cancelled", UNACQUIRED),
            ],
        )
        code, out = run(fake)
        self.assertEqual(code, 0)
        self.assertEqual(fake.reruns(), ["7"])
        self.assertIn("--failed", fake.calls[-1])
        self.assertIn("hashes run 7 (attempt 1): rerun [ci / macos-arm64]", out)

    def test_a_failed_test_beside_an_unacquired_job_is_left_alone(self) -> None:
        fake = Fake()
        fake.add_repo("logger")
        fake.add_run(
            "logger",
            8,
            [("ci / linux-tsan", "failure", ""), ("ci / macos-arm64", "cancelled", UNACQUIRED)],
        )
        code, out = run(fake)
        self.assertEqual((code, fake.reruns()), (0, []))
        self.assertIn("a job failed", out)

    def test_a_cancellation_for_another_reason_is_left_alone(self) -> None:
        fake = Fake()
        fake.add_repo("reactor")
        fake.add_run(
            "reactor", 9, [("ci / macos-arm64", "cancelled", "The operation was canceled.")]
        )
        run(fake)
        self.assertEqual(fake.reruns(), [])

    def test_a_run_is_rerun_at_most_attempts_times(self) -> None:
        fake = Fake()
        fake.add_repo("http")
        fake.add_run("http", 10, [("ci / macos-arm64", "cancelled", UNACQUIRED)], attempt=3)
        _, out = run(fake, "--attempts", "3")
        self.assertEqual(fake.reruns(), [])
        self.assertIn("already run 3 times", out)

    def test_a_dry_run_reruns_nothing(self) -> None:
        fake = Fake()
        fake.add_repo("io")
        fake.add_run("io", 11, [("ci / macos-arm64", "cancelled", UNACQUIRED)])
        _, out = run(fake, "--dry-run")
        self.assertEqual(fake.reruns(), [])
        self.assertIn("dry run", out)

    def test_only_repositories_on_the_shared_workflow_are_swept(self) -> None:
        fake = Fake()
        fake.add_repo("website", ci="name: ci\non: [push]\njobs: {}\n")
        fake.add_run("website", 12, [("build", "cancelled", UNACQUIRED)])
        run(fake)
        self.assertEqual(fake.reruns(), [])


if __name__ == "__main__":
    unittest.main()
