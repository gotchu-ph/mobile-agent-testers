# Deferred-minors device QA - p-qa-staff1 (100%)

Read `AGENT_BRIEF.md` and `briefs/full-qa/runtime-state.json` first. Sign in with `+639171234600` and OTP `123456`; accept Privacy Policy/legal re-consent if prompted. Test stack only. Capture screenshots and report PASS/FAIL per item; separate product defects from fixture/harness issues.

## Account
- Partner `p-qa-staff1` STAFF at 100% on B4 (`FULLQA Staff One Jobs`). Active job `GTC-2026-000146`; paired customer chat booking `GTC-2026-000148` (ON_THE_WAY) with c-qa-service. Pair chat has seeded system notice `Call ended · 0:42`.

## Mission
1. **P11 staff Charge-extra copy (fixed rerun)**: Open active job `GTC-2026-000146` -> Charge extra -> select extra charge -> tap + to quantity 2. Verify no "platform markup" / owner payout wording leaks to staff; the sub-line under "Customers pay ?57.50" must match the customer unit price (e.g. `?28.75 · 2`), not internal `?25 · 2`. Stepper buttons >=48dp.
2. **P13 jobs filters**: Jobs -> Status filter and Mode filter sheets: every row >=48dp and selectable; no clipping.
3. **P18 Home carousel**: Home dashboard Current/Ongoing jobs horizontal carousel: first and last cards fully visible with edge padding; second card text/badge not clipped at screen edge.
4. **C7/P15 call notice + paired call**: Open chat for `GTC-2026-000148`; verify seeded call notice shows customer context (`with ...`) and time. Attempt a live audio call to the paired customer: wait briefly after opening chat, call, retry up to 3 times with ~20s gaps if no answer. If connected: verify call state/timer, minimize pill clears header/safety notice/newest message/composer and drag bounds hold; end call; check call-ended notice/tray copy includes context. If no answer, record BLOCKED and report seeded notice evidence.
5. **P5/P6/P10/P12 support (fixed rerun)**: Open support chat with an active account (B4 has active jobs). Greeting chips render/tappable; ask "What is the status of my booking?" -> booking chips must render and be >=48dp; verify no payout fallback chip for staff. Trigger AI-unavailable if reachable: copy says "Open a ticket"; amber card works and persists after Back/reopen. Transcript persists.

## Reporting
Use ~90-110 actions max. Write `results/p-qa-staff1/report.md` and `findings.json`; list each numbered item PASS/FAIL/BLOCKED with screenshot numbers.
