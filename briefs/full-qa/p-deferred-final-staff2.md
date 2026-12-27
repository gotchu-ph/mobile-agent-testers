# Deferred-minors final verification - p-qa-staff2 (130%)

Sign in with `+639171234601` / OTP `123456`; accept legal consent if prompted. Test stack only. Short focused rerun (~40-60 actions). Capture screenshots, report PASS/FAIL only on these checks.

1. **Support booking chip**: Support chat -> send "What is the status of my booking?" -> keyboard dismisses and booking picker appears -> tap chip for active B5 job `GTC-2026-000150` (>=48dp). Must NOT show permission error; must return booking status/context. Back and reopen Support chat: the picker must still be available for the last picker prompt (or tapping chip must still work).
2. **Support composer after send**: With keyboard open at 130%, after sending a message and seeing reply/status card, composer and Send button must remain fully visible above the keyboard. Transcript survives Back/reopen; amber Open a ticket card persists if AI unavailable.
3. **Ticket form no blank + scroll**: Create ticket -> focus Description with keyboard open -> wait 2 seconds: the form body must stay visible (not blank white); swipe up: keyboard stays open, form scrolls so Attachments helper + Gallery/Camera/PDF are reachable above footer. Save/discard draft if needed to leave clean.

Write `results/p-qa-staff2/report.md` and `findings.json`.
