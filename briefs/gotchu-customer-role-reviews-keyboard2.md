# Gotchu Customer - review keyboard modal rerun (c-del2)

Read `AGENT_BRIEF.md` first. Test app: Gotchu customer app, Android, English (en-PH), shared test environment. Ignore dark-theme findings.

## Account and fresh job
- Sign in with `c-del2` phone `+639171234592`, OTP `123456` (account Fresh Wallet New). Do NOT delete the account or register a new one.
- Fresh completed/pending-payout job: `GTC-2026-000090` (agent-ben Quick Errand, 27 Dec 2026 15:00) for **Ben's Agent Home Services**.
- Your earlier reviews on `GTC-2026-000085` and `GTC-2026-000088` remain read-only.

## Mission: verify review actions stay visible with the comment keyboard open
1. Sign in, open Bookings/Activity, open `GTC-2026-000090`, tap the review action (Leave a review).
2. Confirm all stars start GREY/unselected with `Tap a star to rate`. Tap the 4th star (4 of 5).
3. Tap the comment field so the soft keyboard opens. Type `role-qa review six: keyboard modal check`.
4. **With the keyboard still open**, confirm `Post review` and `Cancel` are visible/reachable above the keyboard in the review sheet (capture a screenshot with the keyboard open showing both buttons). This is the fix to verify — the sheet should lift/resize above the keyboard and the action row stays pinned at the bottom of the sheet.
5. Submit the review with the keyboard open if possible. Verify success dialog, then reopen `GTC-2026-000090`: read-only review (4 stars, comment, no edit/duplicate action).
6. Check star targets are >=48dp and no crash/blank sheet occurs when opening/closing the review modal or dismissing the keyboard.

## Report
Use about 25 actions. Write `results/c-del2/report.md` + `findings.json` with screenshots, steps, observed vs expected, severity, score /10. Explicitly state whether Cancel/Post review were visible with the keyboard open (screenshot number).
