# Deferred-minors device QA - p-qa-new (100%)

Read `AGENT_BRIEF.md` and `briefs/full-qa/runtime-state.json` first. Sign in with `+639171234602` and OTP `123456`; accept Privacy Policy/legal re-consent if prompted. Test stack only. Capture screenshots and report PASS/FAIL per item; separate product defects from fixture/harness issues. Do NOT resubmit/upload documents or delete the account; leave the B6 rejected fixture intact.

## Account
- Partner `p-qa-new` on rejected B6 (`FULLQA New Provider`) at 100%. Fixture reset docs/address flag for this run.

## Mission
1. **P1/P2 rejected state**: Home should show Application rejected and helper text. Scroll Home to bottom: helper must sit clear of/above bottom tabs. Open Fix application -> tap Resubmit once before fixing to trigger "Fix your address first" / address-fix banner. Open Address, change one field (e.g. House/Lot), Save, return to Fix application: the stale "Fix your address first" banner must be gone (address step now accepted/save persisted). Back out; do not resubmit.
2. **P3/P4 tickets**: Create ticket; focus Subject then Description with keyboard open: Description and Attachments/helper must be reachable above sticky Cancel/Submit footer. Gallery/Camera/PDF buttons >=48dp.
3. **P9/P10 My tickets + support chips**: Create ticket, Cancel -> Save draft; My tickets should show saved draft card without contradictory "No tickets yet" (may say "No submitted tickets yet"). Discard draft at end. In support chat, ask a booking-status question to render booking chips; verify chips >=48dp and greeting common-question chips render/tappable.
4. **P5/P6/P8/P12 support chat**: Verify greeting always has common-question chips (even if catalog slow/empty/offline). Verify transcript survives Back/leave and reopen in same session. Check AI consent error state if reachable (e.g. offline) shows actionable ticket button/copy, no dead "tap Use human support". Leave/reopen to confirm persistence.
5. **P7/P16 settings**: Accessibility screen has non-toggle info row "Larger text" truthfully saying device Display setting controls text size (no fake toggle). Settings Terms of Service / Privacy Policy rows show live Version + Updated date matching the viewer top line.

## Reporting
Use ~90-110 actions max. Write `results/p-qa-new/report.md` and `findings.json`; list each numbered item PASS/FAIL/BLOCKED with screenshot numbers.
