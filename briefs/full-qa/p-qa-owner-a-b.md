# FULLQA p-qa-owner-a - Wave B

Read `AGENT_BRIEF.md` and `briefs/full-qa/runtime-state.json` first. Use only test data from that file. If the app is signed out, sign in with this slot's phone and OTP `123456` (accept Privacy Policy/legal re-consent if prompted). Never delete data/accounts outside your stated scope; leave destructive actions for the last step. Report product defects, fixture/harness failures and blocked steps; separate fixture issues from product bugs. Capture screenshots for every action.

## Account and role
- App: partner; phone `+639171234597`; role: OWNER of isolated business FULLQA Owner A Services (B1).
- Fixture IDs, booking/service names, business names and phone `+639171234607` (when applicable) are in `briefs/full-qa/runtime-state.json`. Use the exact slot entry. Never use production or another slot's account.

## Mission
Mission B (owner management/settings):
1. Business -> Staff: roster, invite history, invite form (open/cancel), staff detail/role/status/remove actions using any fixture dummy staff only (confirm dialogs, do not remove real active staff until final step if fixture allows), phone formatting and active count layout.
2. Business -> Reviews: list, rating filters + With media/comments combination, 1-star empty state, report a fixture review if seeded/available, block dialog copy/cancel only unless watcher seeded report target; verify counts/rating refresh.
3. Business -> Analytics: Daily/Weekly/Monthly/Custom ranges, date validation, values/empty/error, role boundary.
4. Settings: Edit profile keyboard (focus First/Last switch, hardware Back/back arrow), security/password/PIN setup, notification preferences, app permissions, accessibility, language, help center, support tickets, legal pages, earnings tab. Check targets/copy and final layout at 100% font.

## Reporting
Use about 90-120 actions max; stop early only on blocker twice or when scope is complete. Write `results/<persona>/report.md` and `findings.json` per `AGENT_BRIEF.md`. State explicitly which mission items passed, failed, or were blocked/not reachable. Mark fixture/harness failures separately from product bugs.
