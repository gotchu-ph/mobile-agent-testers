# FULLQA c-qa-booker - Wave B

Read `AGENT_BRIEF.md` and `briefs/full-qa/runtime-state.json` first. Use only test data from that file. If the app is signed out, sign in with this slot's phone and OTP `123456` (accept Privacy Policy/legal re-consent if prompted). Never delete data/accounts outside your stated scope; leave destructive actions for the last step. Report product defects, fixture/harness failures and blocked steps; separate fixture issues from product bugs. Capture screenshots for every action.

## Account and role
- App: customer; phone `+639171234604`; role: BOOKER on frozen business B0b at 115% font.
- Fixture IDs, booking/service names, business names and phone `+639171234613` (when applicable) are in `briefs/full-qa/runtime-state.json`. Use the exact slot entry. Never use production or another slot's account.

## Mission
Mission B (manage booking + approvals at 115%):
1. My Bookings Current/History cards; open seeded active/upcoming booking detail: schedule/footer clearance, tracking entry, cancel flow (open/validation; cancel only a dedicated fixture booking if runtime-state marks it safe). Rescheduling is not supported for consumer bookings: verify booking detail shows "Need a different time? Cancel and rebook or contact support" with working Cancel and Contact support actions instead of a reschedule control.
2. Approve the fixture-seeded pending extra charge on the designated booking; verify amount/copy/success and that unrelated bookings untouched. Review prompt/sheet open, rating helper fixed height, keyboard Cancel/Post visibility, close without submitting unless fixture designates a safe review booking.
3. Verify 115% layout across checkout/booking/profile surfaces and accessibility targets; report fixture artifacts vs product bugs.

## Reporting
Use about 90-120 actions max; stop early only on blocker twice or when scope is complete. Write `results/<persona>/report.md` and `findings.json` per `AGENT_BRIEF.md`. State explicitly which mission items passed, failed, or were blocked/not reachable. Mark fixture/harness failures separately from product bugs.
