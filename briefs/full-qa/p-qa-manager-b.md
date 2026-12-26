# FULLQA p-qa-manager - Wave B

Read `AGENT_BRIEF.md` and `briefs/full-qa/runtime-state.json` first. Use only test data from that file. If the app is signed out, sign in with this slot's phone and OTP `123456` (accept Privacy Policy/legal re-consent if prompted). Never delete data/accounts outside your stated scope; leave destructive actions for the last step. Report product defects, fixture/harness failures and blocked steps; separate fixture issues from product bugs. Capture screenshots for every action.

## Account and role
- App: partner; phone `+639171234599`; role: MANAGER of isolated business FULLQA Manager Ops (B3).
- Fixture IDs, booking/service names, business names and phone `+639171234607` (when applicable) are in `briefs/full-qa/runtime-state.json`. Use the exact slot entry. Never use production or another slot's account.

## Mission
Mission B (manager boundaries/reviews/analytics/chat):
1. Business -> Reviews: filters + combined media/comments, 1-star empty heading, report fixture review or verify seeded report/moderation state, block dialog copy/cancel; note count/rating refresh.
2. Business -> Analytics: Daily/Weekly/Monthly/Custom ranges and date validation; compare seeded numbers.
3. Chat/Messages tab (and booking messages): threads, search, options/report, open seeded thread; verify no financial leaks; send message only in dedicated fixture thread.
4. Boundaries: Wallet read-only (no Withdraw/Cash-in/linked payout actions), Staff roster/detail exposes no government IDs, Business profile/storefront management allowed per role, Settings clean. For background push receipt: background the app when fixture says push target ready, wait for notification, open deep link and capture system notification + app state; if no push arrives in window, record blocked with reason.

## Reporting
Use about 90-120 actions max; stop early only on blocker twice or when scope is complete. Write `results/<persona>/report.md` and `findings.json` per `AGENT_BRIEF.md`. State explicitly which mission items passed, failed, or were blocked/not reachable. Mark fixture/harness failures separately from product bugs.
