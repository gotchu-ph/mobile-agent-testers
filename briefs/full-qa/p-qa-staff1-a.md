# FULLQA p-qa-staff1 - Wave A

Read `AGENT_BRIEF.md` and `briefs/full-qa/runtime-state.json` first. Use only test data from that file. If the app is signed out, sign in with this slot's phone and OTP `123456` (accept Privacy Policy/legal re-consent if prompted). Never delete data/accounts outside your stated scope; leave destructive actions for the last step. Report product defects, fixture/harness failures and blocked steps; separate fixture issues from product bugs. Capture screenshots for every action.

## Account and role
- App: partner; phone `+639171234600`; role: STAFF on isolated business FULLQA Staff One Jobs (B4) active job + paired booking.
- Fixture IDs, booking/service names, business names and phone `+639171234607` (when applicable) are in `briefs/full-qa/runtime-state.json`. Use the exact slot entry. Never use production or another slot's account.

## Mission
Mission A (assigned work/arrival/call):
1. Launch/sign in; verify staff tabs only (Home/Chat/Jobs/Settings) and no Business/Wallet/Analytics/Staff/Reviews paths or deep links.
2. Home current jobs/assigned job; Jobs list/detail: details open by default, Block customer hidden, no payout/commission/escrow/dev tools/receipt; scroll-to-top action. Start travel/on the way -> capture arrival proof local preview, upload, thumbnail remains visible; open map/navigate.
3. Chat: assigned thread only, search, send message, verify preview/read state, options/report.
4. PAIRED CALL customer->staff: before the call window run `python3 scripts/android/watch_call.py --timeout 100` in a loop (re-arm up to 3 times) while keeping the paired booking chat visible; accept incoming call, check controls (mute/camera/end), end call. If missed, capture missed-call state and retry once; log barriers. Wave B reverses direction.
5. Extra-charge request: start/open extra-charge flow for the dedicated job if in-progress, submit one safe test request; do not approve/charge.

## Reporting
Use about 90-120 actions max; stop early only on blocker twice or when scope is complete. Write `results/<persona>/report.md` and `findings.json` per `AGENT_BRIEF.md`. State explicitly which mission items passed, failed, or were blocked/not reachable. Mark fixture/harness failures separately from product bugs.
