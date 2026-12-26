# Gotchu Partner - deferred minors manager payout/filter verification (p-mgr)

Read `AGENT_BRIEF.md` first. Test app: Gotchu Partner, Android, English (en-PH), shared test environment. Ignore dark-theme findings. Do NOT report/block/hide reviews, change roles, assign/cancel jobs, or move money in this run. Read-only verification plus Home/Business navigation only.

## Account and fixture
- Sign in as manager with `p-mgr` `+639171234593`, OTP `123456` for **Ben's Agent Home Services**.
- Current state: the fresh c-del1 review was already reported and hidden; Reviews shows 5 reviews at 4.6 (no 6th review). Do not report or modify anything.

## Mission
1. **Manager Home checklist payout row**:
   - On Home, find the `Get ready for launch` checklist and its `Payout account` row (if the checklist is visible; if all steps are complete, use Settings/Help to check whether the card can be shown without changing data, else note not visible).
   - Confirm the `Payout account` row is visibly locked/non-tappable and shows owner-only copy (`Payout accounts are managed by the owner.`), or is absent. Tapping it must NEVER open the Jobs tab or linked-payouts. Capture before/after.
   - Confirm other checklist rows still navigate normally (e.g. Business profile) and return safely with in-screen Back.
2. **Reviews filter chips fit**:
   - Open Business -> Reviews. Verify the entire filter row fits inside the screen with side margins: `With media` and `With comments` chips must not be clipped at the right edge. Confirm chips wrap cleanly if multiple rows.
   - Check the accessibility bounds for `5★`, `3★`, `1★`, and media/comments chips: each should be >=48x48dp (width and height). Toggle `5★` then `With media` to confirm active states/filtered empty/count copy works without reporting; clear back to `All`.
   - Capture Reviews top and one filtered state.
3. **Staff roster separator**:
   - Business -> Staff scroll: each row must show phone separated from assignment count (e.g. `+639171234576 · 0 active assignments`), not `+6391712345760 active assignments`.
4. **Boundary smoke**: manager has no Withdraw/Cash-in and no government IDs on Staff detail; no changes.

## Report
Use about 25 actions. Write `results/p-mgr/report.md` + `findings.json` with screenshots, steps, observed vs expected, severity, score /10. Explicitly state payout row behavior, filter row fit and chip sizes, and roster separator.
