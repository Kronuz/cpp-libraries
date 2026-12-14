#!/usr/bin/env python3
"""Requeues CI jobs that GitHub never started.

When GitHub has no hosted runner of a kind (macOS arm64, most often), it cancels the job with the
annotation "The job was not acquired by Runner of type hosted even after multiple attempts", and
the run fails although nothing ran. This sweeper finds, in the owner's repositories that call the
shared CMake workflow (cmake.yml@main), the ci.yml runs that failed in the last --hours, and reruns
the failed jobs of a run when every job that did not pass was cancelled with that annotation. A
run with any failed test, timeout or other cancellation is left alone, and a run is rerun at most
--attempts times in total.

  requeue_unacquired.py [--dry-run] [--hours N] [--attempts N] [--only NAME[,...]] [--owner OWNER]

Exit status: 0 ok (whatever was found); 2 unusable input or a failed read.
"""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence
from dataclasses import dataclass

import nightly_dispatch as nd

UNACQUIRED = "was not acquired by Runner"
PASSED = {"success", "skipped", "neutral"}


@dataclass(frozen=True)
class Verdict:
    repo: str
    run_id: int
    attempt: int
    action: str  # "rerun", "dry run", or why it was left alone
    jobs: tuple[str, ...]


def unacquired_only(github: nd.Github, repo: str, run_id: int) -> tuple[bool, tuple[str, ...]]:
    """Whether every job of the run's latest attempt that did not pass was never acquired."""
    jobs = github.api(f"repos/{github.owner}/{repo}/actions/runs/{run_id}/jobs?per_page=100")[
        "jobs"
    ]
    failed = [job for job in jobs if job.get("conclusion") not in PASSED]
    names = tuple(job["name"] for job in failed)
    if not failed or any(job.get("conclusion") != "cancelled" for job in failed):
        return False, names
    for job in failed:
        notes = github.api(f"repos/{github.owner}/{repo}/check-runs/{job['id']}/annotations")
        if not any(UNACQUIRED in (note.get("message") or "") for note in notes):
            return False, names
    return True, names


def sweep(
    github: nd.Github, repos: Sequence[str], since: float, attempts: int, dry_run: bool
) -> list[Verdict]:
    stamp = nd.datetime.fromtimestamp(since, nd.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    verdicts: list[Verdict] = []
    for repo in repos:
        path = (
            f"repos/{github.owner}/{repo}/actions/workflows/{nd.WORKFLOW}/runs"
            f"?status=failure&created=%3E%3D{stamp}&per_page=50"
        )
        for run in github.api(path)["workflow_runs"]:
            attempt = int(run.get("run_attempt") or 1)
            only, jobs = unacquired_only(github, repo, run["id"])
            if not only:
                action = "a job failed"
            elif attempt >= attempts:
                action = f"already run {attempt} times"
            elif dry_run:
                action = "dry run"
            else:
                github.call(
                    ["run", "rerun", str(run["id"]), "--failed", "-R", f"{github.owner}/{repo}"]
                )
                action = "rerun"
            verdicts.append(Verdict(repo, run["id"], attempt, action, jobs))
    return verdicts


def parse_args(argv: Sequence[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Rerun CI jobs GitHub never started.", epilog="See the module docstring."
    )
    parser.add_argument("--owner", default="Kronuz")
    parser.add_argument("--dry-run", action="store_true", help="decide and print, rerun nothing")
    parser.add_argument("--hours", type=float, default=24, help="look back this far (default 24)")
    parser.add_argument(
        "--attempts", type=int, default=3, help="most attempts a run gets (default 3)"
    )
    parser.add_argument("--only", default="", help="comma-separated repository names")
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None, github: nd.Github | None = None) -> int:
    args = parse_args(argv)
    if args.hours <= 0 or args.attempts < 1:
        print("--hours must be positive and --attempts at least 1", file=sys.stderr)
        return 2
    github = github or nd.Github(args.owner)
    only = {name for name in args.only.split(",") if name}
    try:
        repos = [
            repo.name
            for repo in github.repos()
            if nd.calls_shared_workflow(repo.ci) and (not only or repo.name in only)
        ]
        since = github.clock.time() - args.hours * 3600
        verdicts = sweep(github, repos, since, args.attempts, args.dry_run)
    except nd.GhError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    for verdict in verdicts:
        jobs = ", ".join(verdict.jobs) or "none"
        where = f"{verdict.repo} run {verdict.run_id} (attempt {verdict.attempt})"
        print(f"{where}: {verdict.action} [{jobs}]")
    reran = sum(verdict.action in ("rerun", "dry run") for verdict in verdicts)
    print(f"{len(repos)} repositories, {len(verdicts)} failed runs, {reran} requeued")
    return 0


if __name__ == "__main__":
    sys.exit(main())
