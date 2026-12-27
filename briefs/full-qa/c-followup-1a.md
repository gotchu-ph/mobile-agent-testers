# FULLQA follow-up focused - c-qa-booker (customer 1A)

Read `AGENT_BRIEF.md` and `briefs/full-qa/runtime-state.json` first. Use only test data from that file. Sign in with `+639171234604` and OTP `123456`; accept Privacy Policy/legal re-consent if prompted. Use test stack only; never production. Capture screenshots for every action and separate product bugs from fixture/harness blockers.

## Account
- App: customer; phone `+639171234604`; role BOOKER on frozen business B0b at 115% font.
- Fixture: B0b active `GTC-2026-000124` has one pending extra charge; B0b history `GTC-2026-000160` is completed and eligible for dispute; phone `+639171234613` is the fresh invited-staff phone if referenced.

## Mission (customer 1A)
1. Booking draft/fresh flow on B0b: start a fresh scheduled booking, choose provider/service, save/leave at schedule or details step, reopen draft; verify provider/service/schedule/voucher/amount survive (not blank/stale/dead-end). Cancel/leave without submitting unless completing a safe fixture booking; do not use production data.
2. Rush flow: open B0b Rush request and tap Next; verify visible loading/requesting state or inline validation/error, never silent no-op or silent create/cancel; if cancelling request, verify confirmation and toast. Record exact outcome (eligible/no provider/error).
3. Wallet Add money: go to Wallet > Cash In, enter amount, Continue; verify QR/loading/error/service-unavailable always renders (no black screen/dev overlay); screenshot QR and test retry if error.
4. Schedule dates: open service schedule step; verify Today/Tomorrow and date chips use Manila calendar (Dec 28-30 2026 available/not skipped), preserve selected date. Screenshot.
5. Reschedule disposition: open B0b active booking detail; verify "Need a different time? Cancel and rebook or contact support" note/actions and working Contact support path; no reschedule control.
6. Dispute flow: on completed history booking verify file-new-dispute entry is visible/reachable; check consistent SLA/countdown copy in any existing notice/detail and 48dp evidence buttons. No need to submit a real dispute if it mutates fixture; open form and cancel/back if safe.
7. Approve seeded pending extra charge on active booking if still pending; verify QR/amount and approval copy.

## Reporting
Use about 80-110 actions max; stop after two blockers or scope complete. Write `results/c-qa-booker/report.md` and `findings.json`; mark each numbered item PASS/FAIL/BLOCKED with evidence.
