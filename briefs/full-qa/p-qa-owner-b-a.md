# FULLQA p-qa-owner-b - Wave A

Read `AGENT_BRIEF.md` and `briefs/full-qa/runtime-state.json` first. Use only test data from that file. If the app is signed out, sign in with this slot's phone and OTP `123456` (accept Privacy Policy/legal re-consent if prompted). Never delete data/accounts outside your stated scope; leave destructive actions for the last step. Report product defects, fixture/harness failures and blocked steps; separate fixture issues from product bugs. Capture screenshots for every action.

## Account and role
- App: partner; phone `+639171234598`; role: OWNER of isolated business FULLQA Owner B Finance (B2). Partner app is light-only (accepted limitation: `userInterfaceStyle: "light"`); check light-theme readability/contrast, not dark mode.
- Fixture IDs, booking/service names, business names and phone `+639171234613` (when applicable) are in `briefs/full-qa/runtime-state.json`. Use the exact slot entry. Never use production or another slot's account.

## Mission
Mission A (financial surfaces, dark theme):
1. Launch in dark theme; check contrast/readability on Home and tabs.
2. Wallet tab: summary, available/earnings, transactions history/detail, withdraw flow (open/validate; do not submit a real withdrawal unless fixture has no-money test and brief explicitly allows), settlements, cash-in, linked payouts (view/edit to validation only), incentives.
3. Jobs/list/detail on seeded fixture completed/pending-payout/summary outcome jobs: receipt, summary outcomes (completed/provider-resolution/customer-resolution), cash-confirm if cash job seeded. Verify money figures, totals, permissions.
4. Check dark-mode contrast on every screen touched; report clipped/illegible/overlap/targets <48dp. Leave balance/account state unchanged unless a safe validation step is explicitly seeded.

## Reporting
Use about 90-120 actions max; stop early only on blocker twice or when scope is complete. Write `results/<persona>/report.md` and `findings.json` per `AGENT_BRIEF.md`. State explicitly which mission items passed, failed, or were blocked/not reachable. Mark fixture/harness failures separately from product bugs.
