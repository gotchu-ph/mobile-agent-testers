# FULLQA c-qa-new - Wave B

Read `AGENT_BRIEF.md` and `briefs/full-qa/runtime-state.json` first. Use only test data from that file. If the app is signed out, sign in with this slot's phone and OTP `123456` (accept Privacy Policy/legal re-consent if prompted). Never delete data/accounts outside your stated scope; leave destructive actions for the last step. Report product defects, fixture/harness failures and blocked steps; separate fixture issues from product bugs. Capture screenshots for every action.

## Account and role
- App: customer; phone `+639171234603`; role: NEW customer on frozen business B0a.
- Fixture IDs, booking/service names, business names and phone `+639171234607` (when applicable) are in `briefs/full-qa/runtime-state.json`. Use the exact slot entry. Never use production or another slot's account.

## Mission
Mission B (error paths, profile, lists):
1. `service/failure` or induced safe failure/no-network state if achievable through app controls; inspect error/retry/empty copies; do not corrupt network or leave failed draft stuck.
2. Profile/Edit profile, saved addresses, payment methods, notification preferences, Activity/notifications, Current vs History cards, receipt/history/rebook smoke. Support ticket/help (draft only).
3. Verify text wrapping, footer/tab clearance, keyboard focus/back, and report fixture vs product issues. Do not submit a real booking in Wave B unless needed for a failure path and mark any created ID.

## Reporting
Use about 90-120 actions max; stop early only on blocker twice or when scope is complete. Write `results/<persona>/report.md` and `findings.json` per `AGENT_BRIEF.md`. State explicitly which mission items passed, failed, or were blocked/not reachable. Mark fixture/harness failures separately from product bugs.
