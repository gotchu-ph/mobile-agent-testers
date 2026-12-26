# Gotchu Partner - role QA: staff privacy rerun (p-staff1 / p-staff2)

Read `AGENT_BRIEF.md` first. Test app: Gotchu Partner, Android, English (en-PH), shared test environment. Ignore dark-theme findings.

## Account and jobs (already completed)
- Sign in with OTP `123456` (no SMS):
  - `p-staff1` (+639171234594) -> assigned **only** `GTC-2026-000087` (agent-ben Quick Errand, customer Fresh New, 9:00 PM).
  - `p-staff2` (+639171234595) -> assigned **only** `GTC-2026-000084` (agent-ben Quick Errand, customer Fresh Wallet New, 7:00 PM).
- Both jobs are already completed and in Pending Payout. Do NOT create bookings, change job state, or use any developer/payout action.

## Mission: verify staff privacy fixes
1. Open Jobs; confirm you still see ONLY your assigned job (`000087` for staff1, `000084` for staff2). No other job/customer/financial list data is visible anywhere.
2. Open your job detail and scroll top to bottom. Verify:
   - **No payout card**: no "Your payout", no "After Gotchu's commission", no "Includes Gotchu's commission", no commission/fee percentage/payout figures. A simple operational "Customer total" (₱69) is allowed.
   - **No wallet/withdraw/earnings wording** after completion: no "Pending payout" card about earnings being added to your wallet, no "Withdraw from wallet", no release countdown/earnings card, no "Your earnings". A neutral Pending Payout/Completed status is allowed.
   - **No Dev tools panel** anywhere (no "Dev tools", no DEV: ADVANCE/BACK/DIAGNOSTICS/PENDING PAYOUT/SUBMIT QUEUED PAYOUTS buttons or API endpoint strings).
   - Service line items do not expand to show a per-line base-price/payout breakdown.
3. Check "View Receipt": if blocked, the message must not falsely say only assigned staff may open receipts; report the exact copy.
4. Open Settings/Profile quickly: still no Business/Wallet/Analytics/Reviews/Staff roster/Linked payouts/cash-in/withdraw.
5. Report any remaining payout/commission/dev-tool/withdraw surface with screenshot numbers and exact text.

## Report
Use about 25 actions. Write `results/<persona>/report.md` + `findings.json` with screenshots, observed vs expected, severity, score /10.
