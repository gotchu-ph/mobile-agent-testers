# FULLQA follow-up focused - c-qa-booker (customer 1A)

Read `AGENT_BRIEF.md` and `briefs/full-qa/runtime-state.json` first. Use only test data from that file. Sign in with `+639171234604` and OTP `123456`; accept Privacy Policy/legal re-consent if prompted. Use test stack only; never production. Capture screenshots for every action and separate product bugs from fixture/harness blockers.

## Account
- App: customer; phone `+639171234604`; role BOOKER on frozen business B0b at 115% font.
- Fixture: B0b active `GTC-2026-000124` has one pending extra charge; B0b history `GTC-2026-000160` is in PENDING_PAYOUT (shown as Completed) with an open dispute window; phone `+639171234613` is the fresh invited-staff phone if referenced. If a leftover saved scheduled draft exists on Home from a prior run, use it for the Rush replacement warning check and discard/clean it as part of step 1/2.

## Mission (customer 1A)
1. Booking draft/fresh flow on B0b: start a fresh scheduled booking, choose provider/service, save/leave at schedule or details step, reopen draft; verify provider/service/schedule/voucher/amount survive (not blank/stale/dead-end). Cancel/leave without submitting unless completing a safe fixture booking; do not use production data.
2. Rush flow: open B0b Rush request; Booking Details should now show the selected service + price (carried from the listing). If a saved scheduled draft exists, tapping Next must warn "Replace saved draft?" before dispatch; tap "Keep draft" first and confirm the saved draft still appears on Home, then return, tap Next, confirm "Start Rush". Verify visible loading/requesting state or inline validation/error, never silent no-op or silent create/cancel; if cancelling request, verify confirmation and toast. Record exact outcome (matched/no provider/error).
3. Wallet Add money: go to Wallet > Cash In, enter amount, Continue. **Known security behavior:** Add money and payment QR screens set Android FLAG_SECURE, so screenshots are black and UI dumps may repeat the previous screen. Do NOT report the black capture as a product bug. Tap Continue, wait ~3 seconds, then navigate Back and continue; record that the form accepted the amount and Continue was tapped. DEV TOOLS visible on payment QR is a test-build-only affordance and accepted.
4. Schedule dates: open service schedule step; verify selected date/schedule uses Manila calendar (Dec 28-30 2026 available/not skipped) and is preserved when returning.
5. Reschedule disposition: open B0b active booking detail; verify "Need a different time? Cancel and rebook or contact support" note/actions and working Contact support path; no reschedule control.
6. Dispute flow: on `GTC-2026-000160` (Completed) verify the file-new-dispute entry/panel is visible/reachable; check consistent SLA/countdown copy and 48dp evidence buttons. Do not submit a real dispute (open form and cancel/back) so the fixture stays clean.
7. Extra charge on active booking: open Review extra charge and tap Pay with QR Ph to verify amount/QR. Do NOT simulate payment. Tap Close on the QR, then reopen Review extra charge: it must offer an enabled "Generate new QR" (not a dead-end disabled "Payment processing" button or no-op refresh); tap it and confirm a fresh QR/amount appears. Close again. Also verify the Completed booking detail no longer shows the “Need a different time? Cancel and rebook…” card.

## Reporting
Use about 80-110 actions max; stop after two blockers or scope complete. Write `results/c-qa-booker/report.md` and `findings.json`; mark each numbered item PASS/FAIL/BLOCKED with evidence.
