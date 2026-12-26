# Gotchu Customer - review keyboard modal rerun 2 (c-del1)

Read `AGENT_BRIEF.md` first. Test app: Gotchu customer app, Android, English (en-PH), shared test environment. Ignore dark-theme findings.

## Account and fresh job
- Sign in with `c-del1` phone `+639171234591`, OTP `123456` (account Fresh New). Do NOT delete the account or register a new one.
- Fresh completed/pending-payout job: `GTC-2026-000091` (agent-ben Quick Errand, 27 Dec 2026 18:00) for **Ben's Agent Home Services**.
- Your earlier reviews remain read-only.

## Mission: verify review sheet renders its body AND keeps actions visible with keyboard open
1. Sign in, open Bookings/Activity, open `GTC-2026-000091`, tap the review action (Leave a review).
2. **Body check first**: the sheet must show the star row (five grey stars), `Tap a star to rate`, the comment field, Photos/Video sections, and Cancel/Post review. Capture screenshot. If the body is blank/collapsed, report blocker immediately.
3. Tap the 5th star (5 of 5). Tap the comment field so the soft keyboard opens; type `role-qa review seven: keyboard modal final`.
4. **With the keyboard still visible**, confirm `Post review` and `Cancel` are visible/reachable above the keyboard (capture screenshot). The action row should stay pinned above the keyboard; scroll the form if needed to reach the comment field while buttons remain visible.
5. Submit with the keyboard open (or dismiss keyboard only if truly blocked, and report). Verify success dialog, then reopen `GTC-2026-000091`: read-only review (5 stars, comment, no edit/duplicate action).
6. Confirm star targets >=48dp and no blank/collapsed sheet when opening/closing the modal.

## Report
Use about 25 actions. Write `results/c-del1/report.md` + `findings.json` with screenshots, observed vs expected, severity, score /10. Explicitly state: body visible? Cancel/Post review visible with keyboard open (screenshot number)?
