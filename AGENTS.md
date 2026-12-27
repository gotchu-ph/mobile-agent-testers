# mobile-agent-testers agent rules

Every push to `main` runs `.github/workflows/tests.yml` (Python 3.9 + 3.13 on Ubuntu). Keep `main` green.

## Before pushing any change to `scripts/`, `tests/`, or `.github/workflows/`

Linux CI is the authority; Windows has unrelated POSIX-path failures. Locally run at least the fast checks that cover the area changed:

```bash
python -m compileall -q scripts tests
python -m unittest tests.test_qa_full tests.test_matrix tests.test_watch_call -v
python -m unittest tests.test_codex_agent.CodexAgent.test_same_commands_and_files_as_claude tests.test_opencode_agent.OpenCodeAgent.test_same_commands_and_files_as_claude tests.test_opencode_agent.OpenCodeAgent.test_what_the_rules_let_through -v
```

On Linux/macOS/WSL, run the full suite instead:

```bash
python3 -m unittest discover -s tests -v
for f in $(git ls-files '*.sh'); do bash -n "$f"; done
shellcheck -S warning $(git ls-files '*.sh')
```

If a check cannot run locally (no Linux/Docker/WSL), keep the change to the minimum, run the targeted tests above, then push and immediately watch CI:

```bash
gh run watch <run-id> --repo gotchu-ph/mobile-agent-testers --interval 20 --exit-status
```

Do not dispatch QA runs or stack more commits while `Tests` is red.

## Sync rules

- Changing `ALLOWED` in `scripts/android/run_agent.sh`, `scripts/codex_agent.py`, or `scripts/opencode_agent.py`: update the expected command/permission lists and allow/deny cases in `tests/test_codex_agent.py` and `tests/test_opencode_agent.py` in the same commit.
- Tests must use Python stdlib only. The workflow installs no pip packages. If a new third-party import is unavoidable, add the install step to `.github/workflows/tests.yml` for both Python versions in the same commit (prefer stdlib instead).
- Changing `workflow_dispatch` inputs in `agent-testers.yml`: update the token/count assertions in `tests/test_qa_full.py` (GitHub caps at 25 inputs).
- Adding or renaming files under `scripts/android/`: update permission lists and `tests/test_*` references together.
- Brief-only commits under `briefs/` still trigger `Tests`; confirm the latest `Tests` run is green before dispatching QA.
