# Gotchu Customer - deferred minors review flow (c-del1)

Read `AGENT_BRIEF.md` first. Test app: Gotchu customer app, Android, English (en-PH), shared test environment. Ignore dark-theme findings (deferred).

## Account and fresh job
- Sign in with `c-del1` phone `+639171234591`, OTP `123456` (account Fresh New). Do NOT delete the account or register a new one.
- Fresh unreviewed completed/pending-payout job: `GTC-2026-000094` (Ben's Agent Home Services, `agent-ben Quick Errand`, scheduled 28 Dec 2026 13:00 Manila). It has no review yet.

## Mission: verify the adjusted review form and Activity prompt
1. Sign in, open Bookings/Activity, open `GTC-2026-000094`, tap Leave a review.
2. **Sheet body**: confirm the sheet opens fully and shows five GREY stars, helper `Tap a star to rate`, comment field, Photos/Video sections, and Cancel / Post review. Capture screenshot.
3. **Fixed helper row (no shift)**: tap the 3rd star, then the 5th star. The helper must change from `Tap a star to rate` to `3 of 5 selected` then `5 of 5 selected`; the sheet/comment field/buttons must NOT jump vertically (compare screenshot positions). Star targets must be comfortably tappable (>=48dp).
4. **Keyboard-safe sheet**: tap the comment field, type `deferred-qa review: keyboard helper date check`. With the keyboard open, verify Cancel and Post review stay visible/pinned above the keyboard (capture screenshot). Submit the review and verify the success dialog.
5. **Read-only + date**: reopen `GTC-2026-000094`; confirm the existing review is read-only (5 stars, comment, no edit/duplicate action). Check the displayed review date is the Manila calendar date for today (not a day earlier from UTC) and is consistent with the booking/current date. Capture it.
6. **Stale Activity prompt**: open Activity (or Notifications/Home as applicable) and confirm there is no `Rate your service` / review prompt remaining for `GTC-2026-000094`. Other older activity is fine; report only this booking's stale prompt.
7. **Layout smoke**: on Home/My Bookings check the provider name is not cut mid-title; open a booking detail and confirm the bottom sticky footer does not cover the schedule card/content.

## Report
Use about 30 actions. Write `results/c-del1/report.md` + `findings.json` with screenshots, steps, observed vs expected, severity, score /10. Explicitly state whether the helper row changed without shifting the sheet and whether the Activity prompt disappeared.
