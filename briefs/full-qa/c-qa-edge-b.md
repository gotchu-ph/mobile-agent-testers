# FULLQA c-qa-edge - Wave B

Read `AGENT_BRIEF.md` and `briefs/full-qa/runtime-state.json` first. Use only test data from that file. If the app is signed out, sign in with this slot's phone and OTP `123456` (accept Privacy Policy/legal re-consent if prompted). Never delete data/accounts outside your stated scope; leave destructive actions for the last step. Report product defects, fixture/harness failures and blocked steps; separate fixture issues from product bugs. Capture screenshots for every action.

## Account and role
- App: customer; phone `+639171234606`; role: CUSTOMER settings/edge at 130% font.
- Fixture IDs, booking/service names, business names and phone `+639171234607` (when applicable) are in `briefs/full-qa/runtime-state.json`. Use the exact slot entry. Never use production or another slot's account.

## Mission
Mission B (delete/re-entry + wallet/referral/deep links at 130%):
1. Referrals/vouchers/wallet/cash-in screens; verify values and layout without moving real money unless fixture seeds a test-safe top-up.
2. Deep links/404/offline/keyboard checks reachable in app; deny permission prompts where safe.
3. Last step: delete this slot's fixture consumer account through delete-account flow: test validation (empty/wrong confirmation), complete if allowed, verify account-deleted screen, signed-out/relaunch state, then OTP `123456` on same phone and confirm clean fresh registration/guest Home with no old data. If delete is unsafe/blocked because wallet balance or fixture shared state, stop and record blocked with reason. Verify 130% layout throughout.

## Reporting
Use about 90-120 actions max; stop early only on blocker twice or when scope is complete. Write `results/<persona>/report.md` and `findings.json` per `AGENT_BRIEF.md`. State explicitly which mission items passed, failed, or were blocked/not reachable. Mark fixture/harness failures separately from product bugs.
