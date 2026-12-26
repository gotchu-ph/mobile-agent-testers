# Gotchu Customer - deferred minors layout/time (c-del2, 115% font)

Read `AGENT_BRIEF.md` first. Test app: Gotchu customer app, Android, English (en-PH), shared test environment. Ignore dark-theme findings. This device uses larger text (115%) — judge clipping and bottom-nav overlap on this device.

## Account and fresh job
- Sign in with `c-del2` phone `+639171234592`, OTP `123456` (account Fresh Wallet New). Do NOT delete the account or register a new one.
- Fresh unreviewed completed/pending-payout job: `GTC-2026-000095` (Ben's Agent Home Services, `agent-ben Quick Errand`, scheduled 28 Dec 2026 15:00 Manila). Chat thread exists for this job.
- Do NOT submit a review for `GTC-2026-000095` (keep it unreviewed for another run).

## Mission: verify layout, footer/nav clearance, Manila clock and onboarding target
1. **Home / My Bookings cards**: at 115% text, find active/upcoming cards on Home and My Bookings. Provider name must wrap or show fully — not cut mid-title. Scroll to the bottom of Home and My Bookings Current/History lists; cards and last row must clear the bottom tab bar (not hidden behind it).
2. **Booking detail footer**: open `GTC-2026-000095` and scroll to the bottom of the page. Confirm the schedule card/content is not covered by the sticky footer action row; last content can be scrolled above the footer. Capture before/after scroll.
3. **Dispute window notice**: open the customer/provider Messages thread for `GTC-2026-000095` (it is a completed pending-payout job with an open dispute window). If the notice `This service is complete...` / `Closes at <time> • <countdown>` is visible, verify the `Closes at` clock is Manila time (not UTC/device-shifted), makes sense with the countdown, and updates/does not mismatch. Capture it. If the notice is not present, report where you looked and why — do not create a dispute.
4. **Onboarding Browse as guest**: only if you can sign out safely without deleting the account, sign out from the Account/Profile screen, relaunch/reach onboarding if it appears or find `Browse as guest` on the sign-in/onboarding entry. Verify the button is fully visible above the bottom edge, tappable, and reads as a clear button (>=48dp / accessible label). Sign back in with OTP `123456` if needed. If it cannot be reached without deleting/reinstalling, say so — do not delete or reinstall.
5. **Privacy Policy link**: only if the privacy re-consent gate appears naturally (do not force it). If shown, verify `Read the Privacy Policy` is styled consistently as a link/button, underlined or clearly tappable, and >=48dp target. If not shown, note not reachable.
6. **Activity/Review smoke**: open `GTC-2026-000095` review action only if it does not submit — verify body renders and helper `Tap a star to rate` shows; close without posting. Do not submit.

## Report
Use about 35 actions. Write `results/c-del2/report.md` + `findings.json` with screenshots, steps, observed vs expected, severity, score /10. Explicitly state which of the above were reachable and pass/fail.
