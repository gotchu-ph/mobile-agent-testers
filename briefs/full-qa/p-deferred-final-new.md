# Deferred-minors final verification - p-qa-new

Sign in with `+639171234602` / OTP `123456`; accept legal consent if prompted. Test stack only. Short focused rerun (~35-50 actions). Capture screenshots, report PASS/FAIL only on these checks.

1. **Home rejected label**: On rejected B6 Home, the checklist card heading must say "Application rejected" (plus rejection/Fix application row); helper still clears bottom tabs.
2. **Support reopen**: Open Support chat -> send until AI-unavailable -> confirm "Open a ticket" card works. Back, reopen Support chat: amber "Open a ticket" card and transcript persist, and the last AI-unavailable bubble is fully visible (not clipped behind the amber card). No dead "Use human support" copy.
3. **No active booking prompt**: asking "What is the status of my booking?" gives no active-booking message, not "tap active booking below". Do not resubmit/delete.

Write `results/p-qa-new/report.md` and `findings.json`.
