# Gotchu Partner - deferred minors staff jobs + chat (p-staff1 / p-staff2)

Read `AGENT_BRIEF.md` first. Test app: Gotchu Partner, Android, English (en-PH), shared test environment. Ignore dark-theme findings (deferred). `p-staff2` is the 115% font device — judge date text and layout there.

## Account and fresh assignments
- Sign in with your persona phone + OTP `123456`:
  - `p-staff1` (+639171234594) is assigned **only** `GTC-2026-000092` (Ben's Agent Home Services, `agent-ben Quick Errand`, 28 Dec 2026 09:00 Manila, PREPARATION/active).
  - `p-staff2` (+639171234595) is assigned **only** `GTC-2026-000093` (same business/service, 28 Dec 2026 11:00 Manila, PENDING_PAYOUT/completed).
- Do NOT create a business, delete the account, invite anyone, assign/cancel jobs, or do payout/money actions. Use only normal operational actions on your own assigned job.
- Other staff's job, cancelled jobs, and older completed jobs must not appear anywhere for you.

## Mission
1. **Chat tab now shows assigned thread**: open Chat/Messages. Each staff member must see their own assigned job thread in the conversation list (not empty, not the other staff's thread). Open your thread, confirm it is the right job/customer, type and send a short message (e.g. `deferred-qa staff chat check`), verify your bubble appears and list preview updates. Check there are no other staff/customer threads or financial data.
2. **Jobs list/card**: open Jobs/dashboard. You must see only your assigned job. Verify owner/manager-only assignee labels are not required for staff; no other job/customer visible.
3. **Job detail (staff1 active job `000092`)**: open details. Verify the details are fully visible by default (no collapsed `View details` hiding the content). Scroll through the page; verify:
   - No `Block customer` row/control is shown to staff (it was hidden for staff). If present, report.
   - Scroll down far enough to make the header scroll-to-top action appear; verify a header action scrolls to top and no floating button covers amounts/text.
   - No payout/earnings/commission/escrow/dev-tools/wallet/withdraw surfaces. Simple `Customer total` is allowed.
   - Touch targets are easy to tap (back, chat, call, footer actions >=48dp).
4. **Optional arrival proof preview (staff1)**: if the job shows a start/travel action, tap Start travel (`On the way`). On the arrival proof step, capture a proof photo (camera only; point at a blank surface, never a person). Immediately verify the thumbnail shows the just-captured photo without a blank/broken flash, and remains visible after upload. You may stop there — do not complete the job unless needed.
5. **Job detail (staff2 pending-payout job `000093`)**: open details at 115% font. Verify the pending-payout card and completed date/time render cleanly — `4:30 PM` style time must not break so `AM`/`PM` sits alone on a line. Verify `View details`/`Hide details` behavior: details start open; tapping Hide details collapses and View details reopens. Check chat thread remains active/readable for this PENDING_PAYOUT job.
6. **Surfaces**: verify no Business/Analytics/Reviews/Staff roster/Wallet/earnings/payouts/cash-in/withdraw/linked payouts are reachable. Settings/Profile should stay clean.

## Report
Use about 45 actions. Write `results/<persona>/report.md` + `findings.json` with screenshots, steps, observed vs expected, severity, score /10. Explicitly state: chat thread visible and message sent? details open by default? Block customer hidden? date line clean at 115%?
