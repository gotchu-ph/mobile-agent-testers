# FULLQA p-qa-staff2 - Wave A

Read `AGENT_BRIEF.md` and `briefs/full-qa/runtime-state.json` first. Use only test data from that file. If the app is signed out, sign in with this slot's phone and OTP `123456` (accept Privacy Policy/legal re-consent if prompted). Never delete data/accounts outside your stated scope; leave destructive actions for the last step. Report product defects, fixture/harness failures and blocked steps; separate fixture issues from product bugs. Capture screenshots for every action.

## Account and role
- App: partner; phone `+639171234601`; role: STAFF on isolated business FULLQA Staff Two Pending (B5) pending-payout job at 130% font.
- Fixture IDs, booking/service names, business names and phone `+639171234607` (when applicable) are in `briefs/full-qa/runtime-state.json`. Use the exact slot entry. Never use production or another slot's account.

## Mission
Mission A (staff pending-payout job, 130% font):
1. Launch/sign in at 130% font; verify staff-only tabs and no cross-business/other staff jobs visible. Check Home/Jobs/current cards, touch targets >=48dp where applicable.
2. Open seeded pending-payout job: details open by default, Hide/View details toggle, Schedule date/time/AM/PM wrapping, status/layout, no payout/commission/escrow/card/dev tools/receipt action, no Block customer.
3. Chat: assigned thread, subtitle/booking reference wrap, preview updates after send, read state, options/report. Settings/help/legal/support; report clipped text, overlap, target sizes.

## Reporting
Use about 90-120 actions max; stop early only on blocker twice or when scope is complete. Write `results/<persona>/report.md` and `findings.json` per `AGENT_BRIEF.md`. State explicitly which mission items passed, failed, or were blocked/not reachable. Mark fixture/harness failures separately from product bugs.
