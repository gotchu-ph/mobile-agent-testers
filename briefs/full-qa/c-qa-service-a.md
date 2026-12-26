# FULLQA c-qa-service - Wave A

Read `AGENT_BRIEF.md` and `briefs/full-qa/runtime-state.json` first. Use only test data from that file. If the app is signed out, sign in with this slot's phone and OTP `123456` (accept Privacy Policy/legal re-consent if prompted). Never delete data/accounts outside your stated scope; leave destructive actions for the last step. Report product defects, fixture/harness failures and blocked steps; separate fixture issues from product bugs. Capture screenshots for every action.

## Account and role
- App: customer; phone `+639171234605`; role: CUSTOMER on paired booking with staff1 at business B4.
- Fixture IDs, booking/service names, business names and phone `+639171234607` (when applicable) are in `briefs/full-qa/runtime-state.json`. Use the exact slot entry. Never use production or another slot's account.

## Mission
Mission A (in-service tracking/chat/call):
1. Launch/sign in; open paired booking from runtime-state. Verify tracking/map/status sync, Messages thread list/search/open/send/read/report; exercise permissions (camera/mic/location/notifications) allow then later deny/revoke if safe.
2. PAIRED CALL customer->staff: dial from chat; retry up to 3 attempts with backoff while staff1 runner arms `watch_call.py`; when connected check audio/video, mute/camera/end controls; capture call state and notifications. If no answer, capture missed-call state and retry once.
3. Activity notifications, booking detail/status sync. Keep chat messages test-only; do not complete/cancel another slot's booking.

## Reporting
Use about 90-120 actions max; stop early only on blocker twice or when scope is complete. Write `results/<persona>/report.md` and `findings.json` per `AGENT_BRIEF.md`. State explicitly which mission items passed, failed, or were blocked/not reachable. Mark fixture/harness failures separately from product bugs.
