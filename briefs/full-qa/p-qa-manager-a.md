# FULLQA p-qa-manager - Wave A

Read `AGENT_BRIEF.md` and `briefs/full-qa/runtime-state.json` first. Use only test data from that file. If the app is signed out, sign in with this slot's phone and OTP `123456` (accept Privacy Policy/legal re-consent if prompted). Never delete data/accounts outside your stated scope; leave destructive actions for the last step. Report product defects, fixture/harness failures and blocked steps; separate fixture issues from product bugs. Capture screenshots for every action.

## Account and role
- App: partner; phone `+639171234599`; role: MANAGER of isolated business FULLQA Manager Ops (B3).
- Fixture IDs, booking/service names, business names and phone `+639171234607` (when applicable) are in `briefs/full-qa/runtime-state.json`. Use the exact slot entry. Never use production or another slot's account.

## Mission
Mission A (manager operations):
1. Launch/sign in; Home manager dashboard: availability header, request cards/modal Later/Back behavior, notifications, checklist/payout row (if present, must be locked/owner-only).
2. Jobs tab: list/calendar mode, day selection, filters, job cards assignee labels; open seeded assigned job detail: all sections open by default, map, customer photos/notes, questions, scroll-to-top, footer actions. Assign/reassign using the dedicated unassigned fixture job only; check confirmation/team pages.
3. Verify calendar/list cards clear bottom tab bar; no cut text at 100%.

## Reporting
Use about 90-120 actions max; stop early only on blocker twice or when scope is complete. Write `results/<persona>/report.md` and `findings.json` per `AGENT_BRIEF.md`. State explicitly which mission items passed, failed, or were blocked/not reachable. Mark fixture/harness failures separately from product bugs.
