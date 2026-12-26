# Gotchu Partner - role QA: reviews final (p-mgr)

Read `AGENT_BRIEF.md` first for rules, tools and report format. Test app: Gotchu Partner, Android, English (en-PH), shared test environment. Ignore dark-theme findings (deferred).

## Account
- Sign in as manager with phone `+639171234593` and OTP `123456` for **Ben's Agent Home Services** (already onboarded). Do not register/delete anything.
- Customers submitted reviews for this business (4 total, average rating 4.5):
  - `c-del1` (`Fresh N.` masked author): rating 5 comment `role-qa review one: great service` (with photo) on GTC-2026-000083; rating 5 comment `role-qa review three: second job also good` on GTC-2026-000086.
  - `c-del2` (`Fresh N.` masked author): rating 4 comment `role-qa review two: on time and careful` (with photo) on GTC-2026-000085; rating 4 comment `role-qa review four: clean and friendly service` on GTC-2026-000088.
  - Author identity must stay masked (first name + last initial only; no full surname, phone number, email or consumer UUID visible).

## Mission
1. **Business -> Reviews**:
   - Verify all submitted reviews are listed with ratings, comments and media; verify masked author names only (no full names/contact/UUIDs).
   - Exercise rating filters (5, 4, all) and media/comment toggles if present; verify counts/list update and clearing filters restores the list.
   - Verify pagination/empty filter state (e.g. rating 1 with no matches) shows a clean empty state, not stale rows.
2. **Report / block**:
   - Use the in-app report flow on a review (choose a sensible reason such as inappropriate/spam) and confirm the success/confirmation state; verify the report submits without crashing. If a block action is available, verify its confirmation copy; only confirm blocking if the flow clearly allows unblock/reversible QA data (otherwise report and cancel/close; do not permanently hide the only reviews unless reversible).
   - Record exactly what happened (report success, updated badge/hidden state, error).
3. **Manager boundaries recheck**:
   - Staff roster still must not show any government ID document/image/signed URL to manager.
   - Withdraw, cash-in/top-up and linked payout accounts must remain absent/blocked for manager.
   - Wallet/settlement reads remain available; Analytics loads current values (released-escrow net earnings at least ₱240.00; total requests/rates reflect the current jobs including cancelled GTC-2026-000082 and any staff completions) and Daily/Weekly/Monthly/Custom ranges still work.
4. Report any bug with screenshots and exact steps.

## Report
Use about 45 actions. Write `results/p-mgr/report.md` + `findings.json` with screenshots, steps, observed vs expected, severity, score /10.
