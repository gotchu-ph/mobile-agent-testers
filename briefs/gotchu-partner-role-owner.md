# Gotchu Partner - role QA: owner (p-role-owner)

Read `AGENT_BRIEF.md` first for rules, tools and report format. This brief adds the role/reviews/analytics owner mission.
Test app: Gotchu Partner, Android, English (en-PH), shared test environment. Ignore dark-theme findings (deferred) and translation issues.

## Account
- Sign in with your persona phone `+639171234576` using OTP `123456` (existing owner account for **Ben's Agent Home Services**). No SMS is sent.
- Do NOT register a new business, change the phone, or delete the account.
- The business already has an active listing `agent-ben Quick Errand`, weekly availability Mon-Sun 9:00 AM-10:00 PM in City of Tacloban, and a linked GCash settlement account ending 4576.
- Fixture jobs (26 Dec 2026, Asia/Manila):
  - `GTC-2026-000082` (10:00, customer Fresh New) - awaiting assignment
  - `GTC-2026-000084` (19:00, customer Fresh Wallet New) - awaiting assignment
  - `GTC-2026-000083`, `GTC-2026-000085`, `GTC-2026-000086` - completed, pending payout
- Analytics baseline for Daily/Weekly/Monthly (all jobs are 26 Dec):
  - Net earnings `₱180.00`, Conversion `60.0%` (3 of 5 requests), Acceptance `60.0%` (3 of 5 requests), Completion `100.0%` (3 of 3 accepted), Cancellation `0.0%` (0 of 5 requests), Repeat customers `1`.
  - Breakdown: `4 AM-8 AM` `₱180.00`; the other five daily buckets `₱0.00`.
  - Info definitions must say net job earnings exclude top-ups, withdrawals, transfer fees, incentives, adjustments and account closure.

## Mission
1. **Sign in** and confirm you land on the owner experience. Confirm tabs for Business, Wallet and Settings are available.
2. **Analytics** (Business -> Analytics):
   - Verify the six cards, net earnings hero and rates match the baseline above; check Daily, Weekly and Monthly.
   - Open Custom range, pick 26 Dec 2026 to 26 Dec 2026, apply, and confirm the same values and breakdown.
   - Open the info/help sheet and read the definitions; close it.
   - Confirm the zero buckets render cleanly (no crash, no fake non-zero bars).
3. **Reviews** (Business -> Reviews): there are no reviews for this business yet. Verify a clean empty state; filters/toggles must not crash or show stale reviews.
4. **Staff roster & invites** (Business -> Staff):
   - You should see the owner row for Ben's Agent Home Services. As OWNER, viewing the government ID image/document on your own row must work (signed URL loads or a clear document viewer opens).
   - Invite exactly these three numbers through the in-app invite flow:
     - `+639171234593` as **Manager**
     - `+639171234594` as **Staff**
     - `+639171234595` as **Staff**
   - Record any invite error. Do not invite anyone else. Confirm the pending/invited rows appear.
5. **Owner-only money surfaces**:
   - Wallet -> Withdraw screen opens for owner (do NOT submit a withdrawal; open and back out).
   - Settings -> Linked payout accounts opens and shows the linked GCash account ending 4576. Do not edit it.
6. **Jobs list**: open Jobs and confirm the five fixture jobs appear (two awaiting assignment, three pending payout). Do NOT assign them; the manager assigns them in a later stage.
7. Report any mismatch against the fixtures/expected values as a bug (with screenshots). Do not change availability, services, settlement account or job states unless an app blocker forces it (note it).

## Budget
Use at most ~55 actions. Write `results/p-role-owner/report.md` and `findings.json` with screenshot numbers, exact observed vs expected, severity, score /10.
