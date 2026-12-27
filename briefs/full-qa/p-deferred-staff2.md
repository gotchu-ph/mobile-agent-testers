# Deferred-minors device QA - p-qa-staff2 (130%)

Read `AGENT_BRIEF.md` and `briefs/full-qa/runtime-state.json` first. Sign in with `+639171234601` and OTP `123456`; accept Privacy Policy/legal re-consent if prompted. Test stack only. Capture screenshots and report PASS/FAIL per item; separate product defects from fixture/harness issues.

## Account
- Partner `p-qa-staff2` STAFF at 130% on B5. Do not delete the account or alter payouts.

## Mission
1. **P5/P6/P8/P12 support chat at 130%**: Open Support chat. Greeting must show common-question chips (fallback if catalog slow/empty) that render and tap; no dead "tap Use human support" copy. Ask a booking-status question to render booking chips >=48dp. Disclaimer text at bottom must be fully readable at 130% when keyboard closed; open keyboard and confirm it wraps or hides cleanly without clipping/covering Send. Leave chat/back and reopen: transcript must persist for this account. If AI consent error is reachable (e.g. offline), confirm actionable ticket button/copy.
2. **P3/P4/P9 tickets at 130%**: Create ticket with keyboard open: Description, attachment helper, Attachments reachable above sticky footer; Gallery/Camera/PDF >=48dp. Cancel -> Save draft; My tickets saved-draft card should not contradict with "No tickets yet" (may say "No submitted tickets yet"); discard draft.
3. **P13/P7/P16 at 130%**: Jobs filter rows >=48dp; Accessibility non-toggle truthful "Larger text" info row; Settings legal rows show live Version + Updated date matching viewer.
4. **P10 booking chips**: support chat booking chips >=48dp and usable.

## Reporting
Use ~80-100 actions max. Write `results/p-qa-staff2/report.md` and `findings.json`; list each numbered item PASS/FAIL/BLOCKED with screenshot numbers.
