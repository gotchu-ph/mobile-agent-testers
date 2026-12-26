# FULLQA c-qa-booker - Wave A

Read `AGENT_BRIEF.md` and `briefs/full-qa/runtime-state.json` first. Use only test data from that file. If the app is signed out, sign in with this slot's phone and OTP `123456` (accept Privacy Policy/legal re-consent if prompted). Never delete data/accounts outside your stated scope; leave destructive actions for the last step. Report product defects, fixture/harness failures and blocked steps; separate fixture issues from product bugs. Capture screenshots for every action.

## Account and role
- App: customer; phone `+639171234604`; role: BOOKER on frozen business B0b at 115% font.
- Fixture IDs, booking/service names, business names and phone `+639171234607` (when applicable) are in `briefs/full-qa/runtime-state.json`. Use the exact slot entry. Never use production or another slot's account.

## Mission
Mission A (discovery and booking variants, 115%):
1. Launch/sign in. Home/search/filter, provider list/profile/hours/services. Test standard scheduled booking and Rush flow (scanning/rush-services/rush-provider-profile) on frozen business B0b; if Rush cannot find a provider record a blocked finding, then test scheduled custom date/time picker and prefill toggle.
2. Address new/saved, details, booking summary, payment methods, vouchers/referrals/wallet/cash-in screens; choose test-safe payment and complete at most one booking. Verify receipts (cash/wallet/QR variants as reachable), History/rebook.
3. Capture 115% text wrapping, sticky footer clearance, targets >=48dp, keyboard/back, error/empty states.

## Reporting
Use about 90-120 actions max; stop early only on blocker twice or when scope is complete. Write `results/<persona>/report.md` and `findings.json` per `AGENT_BRIEF.md`. State explicitly which mission items passed, failed, or were blocked/not reachable. Mark fixture/harness failures separately from product bugs.
