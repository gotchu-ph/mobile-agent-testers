# FULLQA c-qa-service - Wave B

Read `AGENT_BRIEF.md` and `briefs/full-qa/runtime-state.json` first. Use only test data from that file. If the app is signed out, sign in with this slot's phone and OTP `123456` (accept Privacy Policy/legal re-consent if prompted). Never delete data/accounts outside your stated scope; leave destructive actions for the last step. Report product defects, fixture/harness failures and blocked steps; separate fixture issues from product bugs. Capture screenshots for every action.

## Account and role
- App: customer; phone `+639171234605`; role: CUSTOMER on paired booking with staff1 at business B4.
- Fixture IDs, booking/service names, business names and phone `+639171234607` (when applicable) are in `briefs/full-qa/runtime-state.json`. Use the exact slot entry. Never use production or another slot's account.

## Mission
Mission B (review/dispute/push/block):
1. Review flow on designated seeded completed booking only: open review sheet, select stars (check fixed helper/no shift), comment, optional synthetic media if needed, keyboard Cancel/Post pinned, submit or if read-only inspect existing review; verify date/Manila time and media display. Do not review booked B4 active job.
2. Dispute: inspect seeded open dispute notice/countdown in chat (Manila clock vs countdown) and seeded dispute detail; file a new dispute only on the dedicated fixture booking ID; verify list/detail/support chat.
3. Block/unblock a fixture provider/customer if seeded; background push receipt: background app when runtime-state marks push ready, wait for system notification, tap deep link; if absent within window record blocked with reason.

## Reporting
Use about 90-120 actions max; stop early only on blocker twice or when scope is complete. Write `results/<persona>/report.md` and `findings.json` per `AGENT_BRIEF.md`. State explicitly which mission items passed, failed, or were blocked/not reachable. Mark fixture/harness failures separately from product bugs.
