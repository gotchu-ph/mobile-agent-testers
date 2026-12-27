# Deferred-minors device QA - c-qa-booker (115%)

Read `AGENT_BRIEF.md` and `briefs/full-qa/runtime-state.json` first. Sign in with `+639171234604` and OTP `123456`; accept Privacy Policy/legal re-consent if prompted. Test stack only. Capture screenshots and report PASS/FAIL per item; separate product defects from fixture/harness issues. Do not submit a dispute or pay any charge; leave fixture state safe.

## Account
- Customer `c-qa-booker` at 115% font. Completed history booking: `GTC-2026-000165` (PENDING_PAYOUT). Active booking with pending QRPH extra charge: `GTC-2026-000124`.

## Mission
1. **C1 secure extra-charge QR**: My bookings -> `GTC-2026-000124` -> Review extra charge -> approve/pay with QR Ph to show the QR (do NOT simulate payment). Verify: QR sheet covers header/footer; header behind sheet is not tappable; hardware Back closes; backdrop tap closes. Attempt a screenshot of the QR screen and check recents/app-switcher preview: it must be black/protected (FLAG_SECURE). Close without paying. Record exact result.
2. **C2 115% truncation**: My bookings History completed card date pill; open `GTC-2026-000165` booking details; Search providers/listings (`FULLQA` or Tacloban) list/grid cards; provider profile service rows (name + Recommended badge). Verify service names/dates are readable and not ellipsized at 115% (2 lines allowed).
3. **C3 sticky footer clearance**: Create ticket form (Description, Attachments helper, submit/cancel footer), File a dispute form (evidence controls), and Booking Details bottom content: scroll to verify content is reachable above the sticky footer, not hidden under it.
4. **D1/D2/D3 dispute form**: From `GTC-2026-000165` or Help -> File a dispute, open form with that booking preselected. Verify: deadline/countdown line repeats on form (`Closes at ... · ... left`), all 5 reason options reachable/scrollable including "Other concern", every reason selects, and reason trigger/booking rows/description/evidence buttons feel >=48dp. Do NOT submit; back out clean.
5. **C10 targets**: Check schedule date/time chips or booking flow date cells, ticket type/filter controls, extra-charge Review button, and date/dispute rows are >=48dp (use screen.py accessibility lines/bounds when available).

## Reporting
Use ~90-110 actions max. Write `results/c-qa-booker/report.md` and `findings.json`; list each numbered item PASS/FAIL/BLOCKED with screenshot numbers.
