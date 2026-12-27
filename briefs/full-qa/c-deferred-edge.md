# Deferred-minors device QA - c-qa-edge (130%)

Read `AGENT_BRIEF.md` and `briefs/full-qa/runtime-state.json` first. Sign in with `+639171234606` and OTP `123456`; accept Privacy Policy/legal re-consent if prompted. Test stack only. Capture screenshots, report PASS/FAIL per item, separate product defects from fixture/harness issues. Do not delete the account, submit a dispute, or pay a charge.

## Account
- Customer `c-qa-edge` at 130% font. Completed history booking: `GTC-2026-000171` (PENDING_PAYOUT, fresh dispute window).

## Mission
1. **D1/D2/D3 at 130%**: Open `GTC-2026-000171` -> File a dispute (preselected). At 130% verify: deadline/countdown visible and readable on form; all 5 reason options reachable via scroll and present in accessibility dump; no fifth option clipped at bottom edge; reason trigger/booking rows/description/evidence controls >=48dp. Do NOT submit; back out.
2. **C3/C10 at 130% (fixed rerun)**: Create ticket -> tap Description with keyboard open: the focused Description field must be visible and Cancel/Submit footer must stay above the keyboard; scroll while keyboard stays open so Attachments helper + Gallery/Camera/PDF are reachable above footer; buttons >=48dp; Description/Steps fields >=48dp tall. Check booking details bottom content not hidden under footer.
3. **C2 at 130%**: Search/provider profile/service rows and completed history date pill wrap readably (2 lines allowed), no mid-word clipping.
4. **C8 at 130%**: Profile -> Notification preferences and Saved addresses Back returns to Profile.

## Reporting
Use ~60-80 actions max. Write `results/c-qa-edge/report.md` and `findings.json`; list each numbered item PASS/FAIL/BLOCKED with screenshot numbers.
