# Gotchu Partner - deferred minors manager reviews + boundaries (p-mgr)

Read `AGENT_BRIEF.md` first. Test app: Gotchu Partner, Android, English (en-PH), shared test environment. Ignore dark-theme findings.

## Account and current review dataset
- Sign in as manager with `p-mgr` `+639171234593`, OTP `123456` for **Ben's Agent Home Services**.
- Before your run, customer `c-del1` submitted a fresh 5-star review on `GTC-2026-000094` with comment starting `deferred-qa review: keyboard helper date check`. The business should currently show **6 total reviews, rating ~4.67** (earlier reviews remain; author names stay masked, first name + last initial only).
- Do NOT withdraw/cash-in; do not delete the account or change staff roles. Do not report any review except the fresh `GTC-2026-000094` review.

## Mission
1. **Reviews summary + combined filters**:
   - Open Business -> Reviews. Verify header shows Business rating (~4.7) and total reviews `6`, and the fresh review with comment `deferred-qa review...` is listed.
   - Tap a rating filter (e.g. `5★`) AND `With media` together. Verify both chips stay selected and the request/list reflects the combination (only 5-star reviews with media); tapping `5★` again or `All` clears it. Verify `With media` does not reset the rating filter.
   - Clear filters back to All.
2. **1-star empty state**: tap `1★` (there are no 1-star reviews). Verify the empty heading reads `No 1-star reviews` (not generic `No reviews yet`), and the Business total `6` stays visible at the top. Return to All.
3. **Report the fresh review**:
   - Open the fresh review's Report sheet. Verify the reason rows are >=48dp/easy to tap; select `Spam or misleading`; submit. Verify the green success banner `Review reported` appears and the review disappears from the list.
   - Verify the Business total refreshes to `5` (and rating returns to ~4.60) after the report completes/refresh; if it stays `6`, capture the stale count and report it. Re-open Reviews if needed.
4. **Block dialog copy (do not confirm)**: tap Block on a review; verify the confirmation dialog explains that the customer cannot message/call, that their reviews will be hidden, and that unblocking is available later in Settings > Blocked accounts. Tap Cancel.
5. **Manager boundaries smoke**: confirm manager still has no Withdraw / Cash-in / Linked payout access; Staff roster still hides government IDs; Analytics still loads. (No changes needed.)

## Report
Use about 35 actions. Write `results/p-mgr/report.md` + `findings.json` with screenshots, steps, observed vs expected, severity, score /10. Explicitly state: combined filters held? 1-star heading? report succeeded and total 6->5? block copy exact?
