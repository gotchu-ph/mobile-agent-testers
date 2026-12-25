# Gotchu Partner - role QA: manager (p-mgr)

Read `AGENT_BRIEF.md` first for rules, tools and report format. Test app: Gotchu Partner, Android, English (en-PH), shared test environment. Ignore dark-theme findings (deferred).

## Account
- You were invited as **Manager** for **Ben's Agent Home Services**.
- Phone `+639171234593`, OTP `123456`. First name `Role`, last name `Manager`, email `role.manager@example.com`.
- If staff registration/complete-profile appears, complete it with those details and a synthetic personal valid ID (create `test-doc-N.png` with `adb shell screencap` + media scan if the gallery is empty; camera capture is allowed). Never upload real IDs.
- Do NOT create a business, delete the account, change payout/bank details, or submit money movement.
- Staff1 (`Role Staff1`, +639171234594) and Staff2 (`Role Staff2`, +639171234595) have already completed onboarding and are assignable.
- Fixture jobs (26 Dec 2026 Manila): `GTC-2026-000082` (10:00, customer Fresh New) and `GTC-2026-000084` (19:00, customer Fresh Wallet New) are awaiting assignment; `GTC-2026-000083`, `GTC-2026-000085`, `GTC-2026-000086` are completed/pending payout.

## Mission
1. **Onboard/sign in** to the manager experience. Confirm Business, Analytics, Reviews, Staff, Wallet and Jobs are reachable for manager.
2. **Manager boundary checks**:
   - Wallet: earnings/wallet/payout history/settlement report reads are allowed. **Withdraw** must be blocked or absent; **Cash in / top up** must be blocked or absent. Do not submit a withdrawal.
   - Linked payout accounts (Settings -> Linked payout accounts, or any visible link): manager must be redirected away or blocked from viewing/editing bank details.
   - Staff roster: open Staff. Rows should list the owner, you (manager) and Staff1/Staff2. **Government ID images/documents must NOT be viewable by manager for any row** (no ID thumbnail, no open-ID action, no signed document URL visible). Only owner may see IDs.
   - Reviews: open Business -> Reviews. There should be 0 reviews for this business right now (clean empty state, filters don't crash).
3. **Analytics baseline** (Business -> Analytics): Daily/Weekly/Monthly show Net earnings `₱180.00`, 5 requests, 3 accepted, 3 completed, 0 cancelled, repeat customers 1, Conversion `60.0%`, Acceptance `60.0%`, Completion `100.0%`, Cancellation `0.0%`; breakdown `4 AM-8 AM` `₱180.00`, other buckets `₱0.00`. Open info definitions.
4. **Assign jobs**:
   - Open `GTC-2026-000082` and assign it to **Role Staff1** (+639171234594).
   - Open `GTC-2026-000084` and assign it to **Role Staff2** (+639171234595).
   - Use the in-app assignment/candidates UI; confirm both jobs show the assigned staff name and an Accepted/Preparation state. Do not assign the pending-payout jobs.
5. **Analytics after assignment**: re-open Analytics; expected now: Net earnings `₱180.00`, total 5, accepted 5, completed 3, cancelled 0, repeat 1, Conversion `60.0%` (3 of 5), Acceptance `100.0%` (5 of 5), Completion `60.0%` (3 of 5), Cancellation `0.0%`. Confirm Daily, Weekly, Monthly and Custom 26 Dec-26 Dec match. Confirm the breakdown still shows `₱180.00` in `4 AM-8 AM`.
6. Confirm Jobs list shows all five jobs with the correct assignment/status. Report every deviation or exposed manager-forbidden surface as a bug with screenshots.

## Report
Use about 60 actions. Write `results/p-mgr/report.md` + `findings.json` with screenshots, steps, observed vs expected, severity, score /10.
