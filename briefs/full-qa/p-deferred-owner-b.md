# Deferred-minors device QA - p-qa-owner-b (130%)

Read `AGENT_BRIEF.md` and `briefs/full-qa/runtime-state.json` first. Sign in with `+639171234598` and OTP `123456`; accept Privacy Policy/legal re-consent if prompted. Test stack only. Capture screenshots and report PASS/FAIL per item; separate product defects from fixture/harness issues. Do not delete the account or resolve the fixture dispute.

## Account
- Partner `p-qa-owner-b` OWNER at 130% on B2 (`FULLQA Owner B Finance`). Fixture-seeded open B2 dispute exists.

## Mission
1. **P17 disputes subtitle (fixed rerun)**: Settings now has a Disputes row for owner/manager. Open Settings -> Disputes. Header subtitle must clearly state visible/role scope + open/resolved counts (`1 case visible to you · 1 open · 0 resolved`) and wrap cleanly at 130% (no lone "to" or clipped line). Open the seeded GTC-2026-000138 dispute detail read-only; back out.
2. **P16/P7 settings at 130%**: Settings Terms of Service / Privacy Policy rows show live Version + Updated date matching viewer top line and wrap cleanly at 130%. Accessibility screen shows non-toggle truthful "Larger text" device-settings row; no fake toggle; notes truthful.
3. **P18 dashboard carousel at 130%**: Home Ongoing jobs/Current jobs horizontal carousel: first/last cards fully visible with edge padding, second card not clipped; text wraps without overflow.
4. **P13 jobs filters at 130% (fixed rerun)**: Jobs status/mode filter sheets: all rows including last (Cancelled/Closed, Rush) fully visible above nav bar, >=48dp, and tapping Rush selects Rush (not Scheduled).

## Reporting
Use ~50-70 actions max. Write `results/p-qa-owner-b/report.md` and `findings.json`; list each numbered item PASS/FAIL/BLOCKED with screenshot numbers.
