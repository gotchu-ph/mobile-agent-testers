# FULLQA p-qa-staff1 - Wave B

Read `AGENT_BRIEF.md` and `briefs/full-qa/runtime-state.json` first. Use only test data from that file. If the app is signed out, sign in with this slot's phone and OTP `123456` (accept Privacy Policy/legal re-consent if prompted). Never delete data/accounts outside your stated scope; leave destructive actions for the last step. Report product defects, fixture/harness failures and blocked steps; separate fixture issues from product bugs. Capture screenshots for every action.

## Account and role
- App: partner; phone `+639171234600`; role: STAFF on isolated business FULLQA Staff One Jobs (B4) active job + paired booking.
- Fixture IDs, booking/service names, business names and phone `+639171234607` (when applicable) are in `briefs/full-qa/runtime-state.json`. Use the exact slot entry. Never use production or another slot's account.

## Mission
Mission B (service completion/settings/call back):
1. Continue staff1 dedicated job: start service/in-progress, capture completion proof, complete job; verify status/summary and no payout figures or financial surfaces; test receipt action hidden/denied.
2. PAIRED CALL staff->customer: caller dials the paired customer from chat; retry up to 3 attempts with backoff; callee runner handles accept; check audio/video states and end.
3. Settings/Profile: edit profile keyboard focus switch + hardware Back/in-screen Back, notification preferences, app permissions, accessibility, language, security/PIN, support tickets/help/legal, blocked accounts/chat copy. Report any misleading staff-blocking copy.
4. At end, if fixture marks this slot for deactivation, observe staff deactivation/logout behavior; otherwise do not deactivate.

## Reporting
Use about 90-120 actions max; stop early only on blocker twice or when scope is complete. Write `results/<persona>/report.md` and `findings.json` per `AGENT_BRIEF.md`. State explicitly which mission items passed, failed, or were blocked/not reachable. Mark fixture/harness failures separately from product bugs.
