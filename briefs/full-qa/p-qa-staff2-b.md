# FULLQA p-qa-staff2 - Wave B

Read `AGENT_BRIEF.md` and `briefs/full-qa/runtime-state.json` first. Use only test data from that file. If the app is signed out, sign in with this slot's phone and OTP `123456` (accept Privacy Policy/legal re-consent if prompted). Never delete data/accounts outside your stated scope; leave destructive actions for the last step. Report product defects, fixture/harness failures and blocked steps; separate fixture issues from product bugs. Capture screenshots for every action.

## Account and role
- App: partner; phone `+639171234601`; role: STAFF on isolated business FULLQA Staff Two Pending (B5) pending-payout job at 130% font.
- Fixture IDs, booking/service names, business names and phone `+639171234607` (when applicable) are in `briefs/full-qa/runtime-state.json`. Use the exact slot entry. Never use production or another slot's account.

## Mission
Mission B (role negatives, copy, removal edge):
1. Try negative/deep-link routes/paths that staff must not access (Business, Wallet, Analytics, Reviews, Staff, linked payouts) and verify blocked/redirected with safe UI; do not mutate protected data.
2. Settings -> Blocked accounts / chat conversation options: inspect staff copy and controls; report if promise blocking though unavailable, or if staff can block. Verify no financial data anywhere.
3. Last step only: if runtime state says this slot is designated for staff deactivate/remove, trigger the safe fixture deactivation/removal flow from staff settings or dashboard-provided state; capture confirmation and post-state; otherwise stop and report not designated. Check 130% layout throughout.

## Reporting
Use about 90-120 actions max; stop early only on blocker twice or when scope is complete. Write `results/<persona>/report.md` and `findings.json` per `AGENT_BRIEF.md`. State explicitly which mission items passed, failed, or were blocked/not reachable. Mark fixture/harness failures separately from product bugs.
