# Deferred-minors device QA - p-qa-owner-a (100%)

Read `AGENT_BRIEF.md` and `briefs/full-qa/runtime-state.json` first. Sign in with `+639171234597` and OTP `123456`; accept Privacy Policy/legal re-consent if prompted. Test stack only. Capture screenshots and report PASS/FAIL per item; separate product defects from fixture/harness issues.

## Account
- Partner `p-qa-owner-a` OWNER at 100% on B1 (`FULLQA Owner A Services`). Fixture active booking/chat for blocking: `GTC-2026-000169` (customer c-qa-booker, PREPARATION).

## Mission
1. **P14 blocked-notice placement**: Open job `GTC-2026-000169` -> chat conversation. Verify existing customer message. Open conversation options -> Block customer; confirm. Banner "You blocked ..." must appear inline below header/safety notice, fully readable, not pinned under action tiles/footer or covering composer. Composer/call disabled with blocked copy. Use Unblock at end so fixture customer is not left blocked; confirm banner disappears and composer/call restore. Do not re-block.
2. **P13 jobs filters**: Jobs -> Status filter and Mode filter sheets: all rows >=48dp and selectable.
3. **P18 dashboard carousel**: Home Ongoing jobs/Current jobs horizontal carousel: edge padding present, cards not clipped; second card text/badge fully visible before snap.
4. **P16/P7 settings**: Settings Terms/Privacy rows show live Version + Updated date matching viewer; Accessibility shows non-toggle truthful "Larger text" device-settings row (no fake toggle).
5. **P11 owner copy regression**: Owner Charge extra still shows owner payout/platform markup information as expected (staff1 verifies staff copy separately).

## Reporting
Use ~70-90 actions max. Write `results/p-qa-owner-a/report.md` and `findings.json`; list each numbered item PASS/FAIL/BLOCKED with screenshot numbers.
