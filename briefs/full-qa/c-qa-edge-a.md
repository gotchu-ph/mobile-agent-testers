# FULLQA c-qa-edge - Wave A

Read `AGENT_BRIEF.md` and `briefs/full-qa/runtime-state.json` first. Use only test data from that file. If the app is signed out, sign in with this slot's phone and OTP `123456` (accept Privacy Policy/legal re-consent if prompted). Never delete data/accounts outside your stated scope; leave destructive actions for the last step. Report product defects, fixture/harness failures and blocked steps; separate fixture issues from product bugs. Capture screenshots for every action.

## Account and role
- App: customer; phone `+639171234606`; role: CUSTOMER settings/edge at 130% font.
- Fixture IDs, booking/service names, business names and phone `+639171234607` (when applicable) are in `briefs/full-qa/runtime-state.json`. Use the exact slot entry. Never use production or another slot's account.

## Mission
Mission A (settings/compliance at 130%):
1. Launch/sign in at 130%; Profile/edit profile, security/password/PIN setup, notification preferences, app permissions, accessibility, language, blocked accounts, identity verification, saved addresses, payment methods, help/tickets/legal pages.
2. Open privacy/terms and external legal links; verify accessibility labels/targets, text wrapping, keyboard focus/back, no cut controls. Use read-only/draft actions only. Record any permission denial or empty/error states.

## Reporting
Use about 90-120 actions max; stop early only on blocker twice or when scope is complete. Write `results/<persona>/report.md` and `findings.json` per `AGENT_BRIEF.md`. State explicitly which mission items passed, failed, or were blocked/not reachable. Mark fixture/harness failures separately from product bugs.
