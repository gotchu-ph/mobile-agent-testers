# FULLQA p-qa-new - Wave B

Read `AGENT_BRIEF.md` and `briefs/full-qa/runtime-state.json` first. Use only test data from that file. If the app is signed out, sign in with this slot's phone and OTP `123456` (accept Privacy Policy/legal re-consent if prompted). Never delete data/accounts outside your stated scope; leave destructive actions for the last step. Report product defects, fixture/harness failures and blocked steps; separate fixture issues from product bugs. Capture screenshots for every action.

## Account and role
- App: partner; phone `+639171234602`; role: NEW provider FULLQA New Provider Business (B6); invited_staff_phone +639171234607.
- Fixture IDs, booking/service names, business names and phone `+639171234607` (when applicable) are in `briefs/full-qa/runtime-state.json`. Use the exact slot entry. Never use production or another slot's account.

## Mission
Mission B (reject/reupload/approval + invited staff):
1. New provider account: check status after admin reject/reupload action from fixture; open reupload/documents, upload corrected synthetic test docs, resubmit, verify pending/approved state after admin action; once approved inspect Home/Business setup, catalog/service creation draft, availability, storefront preview.
2. Sign out, then sign in with the fixture-seeded invited staff phone `+639171234607` and OTP `123456` (inspect runtime-state for invite details). Complete invite acceptance, staff registration form (name/email/synthetic ID if required), land on staff Home; verify role surfaces, then sign out (if cleanup is safe) or leave session.
3. Record whether invite token was pre-seeded, any race/stale-state, copy/layout/targets.

## Reporting
Use about 90-120 actions max; stop early only on blocker twice or when scope is complete. Write `results/<persona>/report.md` and `findings.json` per `AGENT_BRIEF.md`. State explicitly which mission items passed, failed, or were blocked/not reachable. Mark fixture/harness failures separately from product bugs.
