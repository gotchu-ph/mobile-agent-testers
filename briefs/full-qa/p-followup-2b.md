# FULLQA follow-up focused - p-qa-staff1 (partner 2B)

Read `AGENT_BRIEF.md` and `briefs/full-qa/runtime-state.json` first. Use only test data from that file. Sign in with `+639171234600` and OTP `123456`; accept Privacy Policy/legal re-consent if prompted. Never use production. Capture screenshots; separate product bugs from fixture/harness blockers.

## Account
- App: partner; phone `+639171234600`; role STAFF on B4 (`FULLQA Staff One Jobs`) with active job `GTC-2026-000146` (PREPARATION) and paired booking `GTC-2026-000148` (ON_THE_WAY) with customer `c-qa-service` `+639171234605`.
- Customer runs the paired call in parallel; coordinate call window via booking chat/`scripts/android/watch_call.py` protocol if available.

## Mission (partner 2B + call pair)
1. Paired call with c-qa-service: verify outgoing/incoming Calling/Ringing/Connected labels and elapsed timer; voice-only truthful copy; mute/minimize/hang up; call Activity/tray item if visible; no duplicate "Call Ended" rows after repeated hang-up taps. Verify minimized call pill avoids latest chat message/composer.
2. Chat/book ref masking: in paired booking chat send `GTC-2026-000148`; verify digits are preserved. Send synthetic phone-like `09171234567`; verify masked/blocked per policy. Check Activity/notification category/row for call outcome and copy points to booking.
3. Jobs/early guard: inspect active job `GTC-2026-000146` and paired job; verify early start/complete warning or guard messaging, stale arrival-photo urgent alert clears after proof/complete if applicable, active assignments visible; steppers/filters/date/time controls >=48dp.
4. Support/tickets/disputes: support chat keyboard/insets keep input/Send visible; pressing Enter once must send exactly one message and get one AI answer (no duplicate bubble/answer). Ticket create validation/Cancel save draft; after Save draft verify My tickets shows a "Saved draft" card and reopening restores the subject; discard it after checking. Check Disputes index/detail/new reachable from Jobs/Help/filter (B2 seeded dispute may belong to owner-B; report visibility as staff). Verify staff blocked-account copy and no payout/platform markup leakage on staff extra-charge/catalog surfaces.
5. Settings/profile/polish: Edit profile keyboard Next/IME; notification prefs promo cadence Off shows Off; language/accessibility/legal entries; 130% font check for booking ref wrap/copy icon inside and sticky bars; partner support AI truthful copy; App Links `adb shell pm get-app-links com.gotchu.partner.v1` if shell available.
6. Legal v3 gate acceptance persists and partner Profile shows Version 3.

## Reporting
Use about 80-110 actions max; stop after two blockers or scope complete. Write `results/p-qa-staff1/report.md` and `findings.json`; mark each numbered item PASS/FAIL/BLOCKED with evidence.
