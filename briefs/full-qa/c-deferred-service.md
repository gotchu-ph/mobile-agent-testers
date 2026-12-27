# Deferred-minors device QA - c-qa-service (100%)

Read `AGENT_BRIEF.md` and `briefs/full-qa/runtime-state.json` first. Sign in with `+639171234605` and OTP `123456`; accept Privacy Policy/legal re-consent if prompted. Test stack only. Capture screenshots and report PASS/FAIL per item; separate product defects from fixture/harness issues.

## Account
- Customer `c-qa-service` at 100%. Paired booking with B4/Staff One: `GTC-2026-000148` (ON_THE_WAY). Chat has one seeded system notice: `Call ended · 0:42`.

## Mission
1. **C7/P15 call-ended notice context**: Open Chat/booking conversation for `GTC-2026-000148`. Verify the system call notice shows context (peer name, e.g. `with ...`, and time) in addition to `Call ended · 0:42`; not an anonymous banner. Check Activity/tray if a call notification exists.
2. **C6/C7/P15 paired live call attempt**: Stay on the `GTC-2026-000148` chat/composer and allow an incoming call from p-qa-staff1 (poll/watch for up to ~90s if possible; accept if it rings). If connected: verify call screen state/timer, minimize call, confirm minimized pill clears header/safety notice/newest message/composer and cannot be dragged over them; end call; check call-ended notice/alerts copy includes context. If no call rings after one window, try once more, then record BLOCKED with screenshot and verify the seeded notice above instead.
3. **C6 chat clearance**: Confirm minimized/incoming call UI never covers newest bubble or composer during the attempt.

## Reporting
Use ~50-70 actions max. Write `results/c-qa-service/report.md` and `findings.json`; mark each item PASS/FAIL/BLOCKED with screenshot numbers.
