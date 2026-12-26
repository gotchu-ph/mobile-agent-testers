# Gotchu Customer - review keyboard fix rerun (c-del1)

Read `AGENT_BRIEF.md` first. Test app: Gotchu customer app, Android, English (en-PH), shared test environment. Ignore dark-theme findings.

## Account and fresh job
- Sign in with `c-del1` phone `+639171234591`, OTP `123456` (account Fresh New). Do NOT delete the account or register a new one.
- Fresh completed/pending-payout job: `GTC-2026-000089` (agent-ben Quick Errand, 27 Dec 2026 13:00) for **Ben's Agent Home Services**.
- Your earlier reviews on `GTC-2026-000083` and `GTC-2026-000086` remain read-only.

## Mission: verify review actions stay reachable with the comment keyboard open
1. Sign in, open Bookings/Activity, open `GTC-2026-000089`, tap the review action (Leave a review).
2. Confirm all stars start GREY/unselected and `Tap a star to rate` hint shows. Tap 5th star (5 of 5).
3. Tap the comment field so the soft keyboard opens. Type `role-qa review five: keyboard and star check`.
4. **With the keyboard still open**, check that `Post review` and `Cancel` are visible/reachable (the sheet should lift above the keyboard; scroll if needed). Capture a screenshot with the keyboard open showing the action buttons. This is the main fix to verify.
5. Submit the review. Verify success dialog, reopen `GTC-2026-000089`: read-only review (5 stars, comment, no edit/duplicate action).
6. Verify the star controls are comfortably >=48dp and no stale "Rate your service" prompt remains for reviewed bookings.

## Report
Use about 25 actions. Write `results/c-del1/report.md` + `findings.json` with screenshots, steps, observed vs expected, severity, score /10. Explicitly state whether Cancel/Post review were visible with the keyboard open (screenshot number).
