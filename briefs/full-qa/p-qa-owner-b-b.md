# FULLQA p-qa-owner-b - Wave B

Read `AGENT_BRIEF.md` and `briefs/full-qa/runtime-state.json` first. Use only test data from that file. If the app is signed out, sign in with this slot's phone and OTP `123456` (accept Privacy Policy/legal re-consent if prompted). Never delete data/accounts outside your stated scope; leave destructive actions for the last step. Report product defects, fixture/harness failures and blocked steps; separate fixture issues from product bugs. Capture screenshots for every action.

## Account and role
- App: partner; phone `+639171234598`; role: OWNER of isolated business FULLQA Owner B Finance (B2). Partner app is light-only (accepted limitation); verify light-theme contrast only.
- Fixture IDs, booking/service names, business names and phone `+639171234613` (when applicable) are in `briefs/full-qa/runtime-state.json`. Use the exact slot entry. Never use production or another slot's account.

## Mission
Mission B (disputes/support/account lifecycle, dark theme):
1. Disputes index/detail/new using fixture-seeded independent dispute. Inspect status, timeline, messages, evidence; do not resolve/open against another fixture.
2. Support: support chat, help center, support tickets list/detail/create draft/cancel; blocked accounts list/add validation/cancel.
3. Legal pages; notification preferences/permissions/accessibility/language/security/PIN/edit profile; verify dark contrast and keyboard/Back.
4. Delete account flow using only this slot's fixture account at the end: open delete screen, test validation (case-sensitive DELETE, empty), complete delete if fixture allows and observe account-deleted confirmation, signed-out state, then OTP `123456` on same phone and confirm clean fresh provider re-entry/registration screen. Do not delete until all other Wave B checks are captured; watcher verifies deletion row.

## Reporting
Use about 90-120 actions max; stop early only on blocker twice or when scope is complete. Write `results/<persona>/report.md` and `findings.json` per `AGENT_BRIEF.md`. State explicitly which mission items passed, failed, or were blocked/not reachable. Mark fixture/harness failures separately from product bugs.
