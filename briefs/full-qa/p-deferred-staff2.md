# Deferred-minors device QA - p-qa-staff2 (130%)

Read `AGENT_BRIEF.md` and `briefs/full-qa/runtime-state.json` first. Sign in with `+639171234601` and OTP `123456`; accept Privacy Policy/legal re-consent if prompted. Test stack only. Capture screenshots and report PASS/FAIL per item; separate product defects from fixture/harness issues.

## Account
- Partner `p-qa-staff2` STAFF at 130% on B5. Do not delete the account or alter payouts.

## Mission
1. **P5/P6/P8/P12 support chat at 130% (fixed rerun)**: Open Support chat (B5 job restored, so active booking exists). Greeting common-question chips render/tap; no dead "tap Use human support" copy. Ask "What is the status of my booking?" -> booking chips render and are >=48dp. Disclaimer readable at 130% closed; open keyboard -> composer and Send button must stay fully visible above keyboard (not clipped), disclaimer hides/wraps cleanly. Trigger AI-unavailable if reachable: amber "Open a ticket" card works and persists after Back/reopen. Transcript persists.
2. **P3/P4/P9 tickets at 130% (fixed rerun)**: Create ticket with keyboard open: focused Description visible, Cancel/Submit footer above keyboard; scroll with keyboard open so attachment helper + Gallery/Camera/PDF are reachable above footer; buttons >=48dp. Save draft -> My tickets shows saved draft without contradictory "No tickets yet"; discard.
3. **P13/P7/P16 at 130% (fixed rerun)**: Jobs -> Status filter and Mode filter sheets: last row (Cancelled/Closed, Rush) fully above nav bar and >=48dp; tapping Rush selects Rush (not Scheduled). Accessibility/legal rows stay PASS.
4. **P10 booking chips**: >=48dp and selecting one sends booking context.

## Reporting
Use ~80-100 actions max. Write `results/p-qa-staff2/report.md` and `findings.json`; list each numbered item PASS/FAIL/BLOCKED with screenshot numbers.
