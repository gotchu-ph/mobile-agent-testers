# Gotchu Customer - role/reviews QA (c-del1 / c-del2)

Read `AGENT_BRIEF.md` first for rules, tools and report format. Test app: Gotchu customer app, Android, English (en-PH), shared test environment. Ignore dark-theme findings (deferred).

## Account
- Sign in with your existing persona phone and OTP `123456` (no SMS):
  - `c-del1`: `+639171234591` (account name Fresh New)
  - `c-del2`: `+639171234592` (account name Fresh Wallet New)
- Do NOT delete the account or register a new one. No new booking is needed: the jobs below are already paid and completed/pending payout for provider **Ben's Agent Home Services** (`agent-ben Quick Errand`).
- Your reviewable bookings:
  - `c-del1`: `GTC-2026-000083` (26 Dec 2026 13:00), `GTC-2026-000086` (17:00)
  - `c-del2`: `GTC-2026-000085` (26 Dec 2026 15:00)
- `c-del1` also has active `GTC-2026-000082` and `c-del2` active `GTC-2026-000084`; those are not reviewable yet and must not offer a review action.

## Mission
1. **Sign in** and open Bookings/Activity. Find the completed/pending-payout fixtures above; confirm provider, status, total (`₱69.00`) and that the active job does not offer a review action.
2. **Submit review**:
   - `c-del1`: on `GTC-2026-000083` open the review action (e.g. Rate service / Write a review). Give `5` stars, comment `role-qa review one: great service`, and attach one photo (synthetic test-doc image created with `adb shell screencap` + media scan if gallery is empty; never a real photo). Submit.
   - `c-del2`: on `GTC-2026-000085` open the review action. Give `4` stars, comment `role-qa review two: on time and careful`, and attach one synthetic photo. Submit.
   - Capture screenshots of the form, filled state and success feedback.
3. **Existing review read-only**: reopen the reviewed booking. The submitted stars/comment/photo must be shown and must not be editable; the submit action must be hidden/disabled. If the app lets you start or submit another review for the same booking, report it as a bug (duplicate must be blocked).
4. **Second booking review** (`c-del1` only): on `GTC-2026-000086`, submit rating `5`, comment `role-qa review three: second job also good` (no photo needed). Reopen to confirm read-only.
5. Verify no other customer's or booking's review/actions appear.
6. Report any error, missing photo/comment, wrong provider/booking link, or duplicate review as a bug with screenshots.

## Report
Use about 35 actions. Write `results/<persona>/report.md` + `findings.json` with screenshots, steps, observed vs expected, severity, score /10.
