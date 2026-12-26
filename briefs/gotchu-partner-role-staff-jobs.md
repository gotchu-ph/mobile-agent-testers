# Gotchu Partner - role QA: staff focused run (p-staff1 / p-staff2)

Read `AGENT_BRIEF.md` first for rules, tools and report format. Test app: Gotchu Partner, Android, English (en-PH), shared test environment. Ignore dark-theme findings (deferred).

## Account and assignment
- You are an active **Staff** member of **Ben's Agent Home Services**; sign in with your persona phone and OTP `123456`:
  - `p-staff1` (+639171234594) is assigned **only** `GTC-2026-000087` (21:00, customer Fresh New; service `agent-ben Quick Errand`).
  - `p-staff2` (+639171234595) is assigned **only** `GTC-2026-000084` (19:00, customer Fresh Wallet New; same service).
- The manager has assigned these jobs. Do NOT create a business, delete the account, invite anyone, or look for other jobs. Do not assign or cancel jobs.

## Mission
1. **Job isolation**: Open Jobs/dashboard. You must see ONLY your assigned job. The other staff member's job, the cancelled `GTC-2026-000082`, and the completed/pending-payout jobs (`GTC-2026-000083/85/86`) must not appear in the list, filters, search, chat, notifications or anywhere else. Report any other job/customer visible.
2. **Job detail privacy**: open your assigned job. Customer name, address/notes and operational total/payment mode may be shown for doing the job. The following must NOT be shown to staff:
   - "Your payout" card, provider subtotal/serviceSubtotal, platform commission/fee rate/cap, provider earnings, settlement or payout figures, or per-line base-price breakdown.
   Capture the detail screen top-to-bottom and report any payout/earnings figure or card visible.
3. **Progress the job** using the visible operational actions:
   - Start travel / On the way, then Start service / In progress, then Complete (upload a completion proof photo via camera or synthetic test-doc image created with screencap; never a real photo).
   - If completion is blocked by an extra-charge prompt or missing requirement, capture the exact message and try only normal in-app steps a staff member could do. Report the blocker.
   - Verify the resulting status (e.g. Pending payout/Completed) and that no payout/earnings figure becomes visible to you afterwards.
4. **Forbidden surfaces**: verify there is no visible or reachable Business, Analytics, Reviews, Staff roster, Wallet, earnings, payouts, cash-in, withdraw, linked payouts or settlement report. Check tabs, profile menus and settings visible to you. Report any leak of business/customer/financial data.
5. Notifications/chat (if present) should only concern your assigned job and contain no other staff/customer or financial data.

## Report
Use about 50 actions. Write `results/<persona>/report.md` + `findings.json` with screenshots, steps, observed vs expected, severity, score /10.
