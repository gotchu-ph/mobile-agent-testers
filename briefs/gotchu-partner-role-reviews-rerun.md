# Gotchu Partner - reviews report fix rerun (p-mgr)

Read `AGENT_BRIEF.md` first. Test app: Gotchu Partner, Android, English (en-PH), shared test environment. Ignore dark-theme findings.

## Account
- Sign in as manager `+639171234593`, OTP `123456` for **Ben's Agent Home Services**. Do not register/delete anything.
- Reviews currently exist for Ben's Agent Home Services: 4-5 customer reviews from `Fresh N.` (c-del1) and `Fresh W.` (c-del2), ratings 5/5/4/4 (and possibly a new 5★ from c-del1 GTC-2026-000089 during the run). Average around 4.5-4.6.
- Author names must remain masked (first name + last initial only; no surname, phone, email or UUID).

## Mission: verify the review-report fix and review media
1. **Business -> Reviews**: capture the list. Verify all visible reviews load, authors masked, comments read; check whether review photos render properly (the previous pass saw one review photo as a broken "No image" box — report if still broken, note which review/rating/comment).
2. **Report a review** (this was broken with 404):
   - Tap Report on the newest review (e.g. `role-qa review five: keyboard and star check` if present, else `role-qa review four: clean and friendly service`).
   - Choose a reason (e.g. Spam or misleading) and tap Submit report.
   - **Expected now**: success/confirmation message and no error; the reported review either hides from the list (pending moderation) or shows reported state. Capture success screenshot. Do NOT retry more than once; if still error, report exact message/status and screenshot.
3. Re-check filters after report/refresh: All / 5★ / 4★ / 1★ empty state and With media toggle still work; note minor copy issues only if they block.
4. **Boundaries**: staff roster shows no government ID documents/images/URLs; Wallet has no Withdraw/Cash-in/Linked payouts for manager; Analytics loads current values (net earnings at least ₱240; ranges work). We do not re-require exact numeric equality; note any mismatch against the visible job states.
5. Do NOT confirm the Block action (just note copy). Do not change bank details or money.

## Report
Use about 30 actions. Write `results/p-mgr/report.md` + `findings.json` with screenshots, steps, observed vs expected, severity, score /10.
