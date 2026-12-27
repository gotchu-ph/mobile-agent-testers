# Deferred-minors device QA - p-qa-staff1 (100%)

Read `AGENT_BRIEF.md` and `briefs/full-qa/runtime-state.json` first. Sign in with `+639171234600` and OTP `123456`; accept Privacy Policy/legal re-consent if prompted. Test stack only. Capture screenshots and report PASS/FAIL per item; separate product defects from fixture/harness issues.

## Account
- Partner `p-qa-staff1` STAFF at 100% on B4 (`FULLQA Staff One Jobs`). Active job `GTC-2026-000146`; paired customer chat booking `GTC-2026-000148` (ON_THE_WAY) with c-qa-service. Pair chat has seeded system notice `Call ended · 0:42`.

## Mission
1. **P11 staff Charge-extra copy**: Open active job `GTC-2026-000146` -> Charge extra. Verify no "platform markup" / owner payout wording leaks to staff; customer total wording neutral. Verify quantity stepper + and − buttons are >=48dp.
2. **P13 jobs filters**: Jobs -> Status filter and Mode filter sheets: every row >=48dp and selectable; no clipping.
3. **P18 Home carousel**: Home dashboard Current/Ongoing jobs horizontal carousel: first and last cards fully visible with edge padding; second card text/badge not clipped at screen edge.
4. **C7/P15 call notice + paired call**: Open chat for `GTC-2026-000148`; verify seeded call notice shows customer context (`with ...`) and time. Attempt a live audio call to the paired customer: wait briefly after opening chat, call, retry up to 3 times with ~20s gaps if no answer. If connected: verify call state/timer, minimize pill clears header/safety notice/newest message/composer and drag bounds hold; end call; check call-ended notice/tray copy includes context. If no answer, record BLOCKED and report seeded notice evidence.
5. **P5/P6/P10/P12 support**: Support chat greeting chips render/tappable; booking chips >=48dp; transcript persists after Back/reopen; no dead "Use human support" text; disclaimer visible.

## Reporting
Use ~90-110 actions max. Write `results/p-qa-staff1/report.md` and `findings.json`; list each numbered item PASS/FAIL/BLOCKED with screenshot numbers.
