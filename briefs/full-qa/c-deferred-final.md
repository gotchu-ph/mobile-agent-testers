# Deferred-minors final verification - c-qa-edge (130%)

Sign in with `+639171234606` / OTP `123456`; accept legal consent if prompted. Test stack only. Short focused rerun (~35-50 actions). Capture screenshots, report PASS/FAIL only on these checks.

1. **Ticket keyboard scroll**: Create ticket (General or Report a bug) -> focus Description with keyboard open -> swipe up inside the form. Keyboard must remain open while the form scrolls; Attachments helper, Gallery/Camera/PDF buttons must become visible above the sticky Cancel/Submit footer (not only after keyboard closes). Also verify Description/Steps fields >=48dp.
2. **Home category label**: Home Popular services -> "Consultation" label must fit without mid-word split ("Consultatio"/"n").
3. **Dispute description target**: Booking `GTC-2026-000171` -> File a dispute; Description field must measure >=48dp tall; deadline and 5 reasons still reachable. Do not submit.

Write `results/c-qa-edge/report.md` and `findings.json`.
