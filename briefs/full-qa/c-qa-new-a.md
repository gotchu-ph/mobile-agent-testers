# FULLQA c-qa-new - Wave A

Read `AGENT_BRIEF.md` and `briefs/full-qa/runtime-state.json` first. Use only test data from that file. If the app is signed out, sign in with this slot's phone and OTP `123456` (accept Privacy Policy/legal re-consent if prompted). Never delete data/accounts outside your stated scope; leave destructive actions for the last step. Report product defects, fixture/harness failures and blocked steps; separate fixture issues from product bugs. Capture screenshots for every action.

## Account and role
- App: customer; phone `+639171234603`; role: NEW customer on frozen business B0a.
- Fixture IDs, booking/service names, business names and phone `+639171234607` (when applicable) are in `briefs/full-qa/runtime-state.json`. Use the exact slot entry. Never use production or another slot's account.

## Mission
Mission A (fresh customer + first booking):
1. Fresh launch: customer onboarding 3 slides (including Browse as guest entry and policy), auth phone/OTP `123456`, registration name/address/referral/review, privacy gate.
2. Home: categories, search, service detail, provider guest wall/profile/operating hours/services; choose frozen business B0a from runtime-state, schedule standard booking using schedule/date/time/reminder/prefill controls, details, summary, payment methods (choose a test-safe method from runtime-state; QR/cash/wallet as available), pay/confirm sandbox only, verify success/receipt and booking detail/list.
3. Check all visible layout/footer clearance, validations, keyboard, empty/error states at 100%. Do not submit a real dispute/review in Wave A.

## Reporting
Use about 90-120 actions max; stop early only on blocker twice or when scope is complete. Write `results/<persona>/report.md` and `findings.json` per `AGENT_BRIEF.md`. State explicitly which mission items passed, failed, or were blocked/not reachable. Mark fixture/harness failures separately from product bugs.
