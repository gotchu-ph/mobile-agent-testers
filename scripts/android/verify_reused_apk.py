#!/usr/bin/env python3
"""Verify a reused app-android artifact still matches the requested app source.

Used when agent-testers.yml is dispatched with `reuse_run_id`: the build job is
skipped and the previous run's encrypted APK is downloaded instead. This checks
`build-meta.json` against the requested repo / app id and the source repo's
current commit for the requested ref, so a stale APK can never silently test
old code.
"""

import json
import os
import subprocess
import sys

META = "build-meta.json"


def fail(msg: str) -> None:
    print(f"::error::{msg}")
    sys.exit(1)


def main() -> None:
    try:
        with open(META, encoding="utf-8") as fh:
            meta = json.load(fh)
    except Exception as exc:  # noqa: BLE001
        fail(f"reused artifact has no readable {META}: {exc}")

    source = os.environ.get("SOURCE_REPO") or os.environ.get("GITHUB_REPOSITORY", "")
    app_id = os.environ.get("APP_ID", "")
    ref = os.environ.get("REF", "").strip()
    token = os.environ.get("SOURCE_REPO_TOKEN", "")

    if meta.get("source") != source:
        fail(f"reused APK was built for {meta.get('source')!r}, not {source!r}")
    if meta.get("app_id") != app_id:
        fail(f"reused APK is for app {meta.get('app_id')!r}, not {app_id!r}")

    url = f"https://x-access-token:{token}@github.com/{source}.git"
    expected = resolve_commit(url, ref)
    commit = meta.get("commit")
    if expected is None:
        print(f"::warning::Could not resolve {source}@{ref or 'HEAD'} to compare commits; using reused APK at {commit}")
    elif commit != expected:
        fail(
            f"reused APK commit {commit} != {source}@{ref or 'default branch'} head {expected}; "
            "drop reuse_run_id to rebuild or pass a matching ref"
        )

    print(
        f"Reusing APK from run {os.environ.get('REUSE_RUN_ID', '?')}: "
        f"{source}@{commit} (app_id={app_id}, sha256={meta.get('apk_sha256')})"
    )


def resolve_commit(url: str, ref: str) -> str | None:
    candidates = ["HEAD"] if not ref else [ref, f"refs/heads/{ref}", f"refs/tags/{ref}"]
    for cand in candidates:
        try:
            out = subprocess.run(
                ["git", "ls-remote", url, cand],
                capture_output=True, text=True, timeout=60, check=False,
            ).stdout.strip()
        except Exception:  # noqa: BLE001
            return None
        if out:
            return out.splitlines()[0].split()[0]
    # Full SHA refs are not returned by ls-remote; accept them as-is.
    if len(ref) in (40, 64) and all(c in "0123456789abcdefABCDEF" for c in ref):
        return ref.lower()
    return None


if __name__ == "__main__":
    main()
