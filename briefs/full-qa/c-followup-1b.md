# FULLQA follow-up focused - c-qa-service (customer 1B)

Read `AGENT_BRIEF.md` and `briefs/full-qa/runtime-state.json` first. Use only test data from that file. Sign in with `+639171234605` and OTP `123456`; accept Privacy Policy/legal re-consent if prompted. Never use production. Capture screenshots; separate product bugs from fixture/harness blockers.

## Account
- App: customer; phone `+639171234605`; role CUSTOMER on paired B4 booking `GTC-2026-000148` with staff1 `+639171234600`.
- Staff1 runs the paired caller/callee call window in parallel; use `scripts/android/watch_call.py` protocol if available or coordinate via booking chat/call.

## Mission (customer 1B)
1. Legal v3 gate: first launch should show Privacy Policy re-consent/gate (synthetic FULLQA v3, Last updated 27 Dec 2026); read opens in-app viewer; Accept succeeds; Profile shows Version 3. Verify in-app Read link is not broken.
2. Paired call with staff1: verify opening/incoming state shows Calling/Ringing/Connected and elapsed timer once connected (not static "Connecting"/"Voice call"), truthful voice-only copy (no fake video on audio), mute/minimize/hang up work; minimized call card sits high-right and does not cover latest message/composer; after end verify call item appears in Activity/tray with provider/booking context.
3. Chat masking: in booking chat send a message containing the booking reference `GTC-2026-000148`; verify reference digits are NOT masked/mangled. Then send a synthetic message with a phone-like number (e.g. `09171234567`) and verify phone is masked/blocked per policy while reference stays intact if combined.
4. Notification preferences: verify device permission shows Denied/Off rather than Unknown when blocked, promotions cadence Off shows Off; Activity unread tab badge must stay lit after opening Bookings while Activity has unread rows, and clear only after opening Activity (not while on another tab).
5. Layout/polish: check 115% extra-charge QR amount/header wrap; referrals code field/Apply code must stay visible above keyboard at 100% and 130% device font if possible; sticky footer/keyboard clearance on notification/settings; saved address full text; in-app support/legal links. Payment/Add-money screens enforce FLAG_SECURE (black screenshots expected, not a bug).
6. App Links: check unknown `gotchu.ph` path fallback is friendly not Ticket error; run `adb shell pm get-app-links com.gotchu.mobile.v1` if shell access is available and record state. Verify notification push receipt if runtime-state/admin push arrives.

## Reporting
Use about 80-110 actions max; stop after two blockers or scope complete. Write `results/c-qa-service/report.md` and `findings.json`; mark each numbered item PASS/FAIL/BLOCKED with evidence.
