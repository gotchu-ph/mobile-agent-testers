# Gotchu Customer - review form rerun (c-del2)

Read `AGENT_BRIEF.md` first for rules, tools and report format. Test app: Gotchu customer app, Android, English (en-PH), shared test environment. Ignore dark-theme findings (deferred).

## Account
- Sign in with `c-del2` phone `+639171234592` and OTP `123456` (account Fresh Wallet New). Do NOT delete the account or register a new one.
- Fresh reviewable job for provider **Ben's Agent Home Services**: `GTC-2026-000088` (agent-ben Quick Errand, completed/pending payout, 27 Dec 2026 10:00).
- Your earlier review on `GTC-2026-000085` already exists and must remain read-only.

## Focus: verify the review form starts with NO star selected
1. Sign in, open Bookings/Activity, open `GTC-2026-000088` and tap the review action (Leave a review).
2. **Before tapping any star**, capture a screenshot and check the star row: all five stars must be grey/unselected and `Post review` must not submit a rating until you pick one. Tap `Post review` with no stars first: expected is a clear prompt ("Choose a rating" / "Tap a star to rate") and no review posted. Record exact behavior.
3. Tap the **4th star** (4 of 5 highlighted), type comment `role-qa review four: clean and friendly service`, optionally attach one synthetic test image (create with `adb shell screencap -p /sdcard/Pictures/qa-review4.png` + media scan if gallery empty). Capture the filled form; confirm `Post review` and `Cancel` stay reachable while the comment keyboard is open (scroll if needed) — report if still hidden behind the keyboard.
4. Submit. Verify success confirmation, then reopen `GTC-2026-000088`: review must be read-only (rating 4, comment, photo if added) with no edit or duplicate submit action.
5. Also verify the star buttons are comfortably tappable (the previous pass measured them at 32dp; expected >=48dp).
6. Check Activity/Bookings briefly: if the old completed job `GTC-2026-000085` still shows a stale "Rate your service" prompt even though your review exists, note it as a remaining minor (known deferred); no duplicate review may be submitted.

## Report
Use about 25 actions. Write `results/c-del2/report.md` + `findings.json` with screenshots, steps, observed vs expected, severity, score /10.
