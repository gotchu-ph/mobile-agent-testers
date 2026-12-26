# Gotchu Partner - deferred minors edit-profile keyboard verification (p-role-owner)

Read `AGENT_BRIEF.md` first. Test app: Gotchu Partner, Android, English (en-PH), shared test environment. Ignore dark-theme findings. Read-mostly run: do not save profile changes, report/block reviews, change roles, assign/cancel jobs, or move money.

## Account and fixture
- Sign in as owner with `p-role-owner` `+639171234576`, OTP `123456` for **Ben's Agent Home Services**.
- Current state: 5 reviews at 4.6 (reported review already hidden), fresh jobs `GTC-2026-000092/93/94/95` exist plus older assigned fixture jobs. Do not modify them.

## Mission
1. **Edit profile keyboard focus switching (major fix)**:
   - Settings -> Edit profile -> tap Edit. Confirm First and Last name fields are editable and keyboard opens.
   - Focus First name from closed keyboard: First name remains visible above the keyboard; header `Save changes` stays reachable.
   - With the keyboard still open, tap Last name directly without closing keyboard: the form must NOT jump to the bottom; Last name (and ideally both name fields) must stay visible above the keyboard and focused, with no blind typing. Capture before/after.
   - With keyboard still open, tap First name back: First name remains visible/above keyboard. Capture.
   - Repeat once from a scrolled position if useful (scroll down, focus a name field) to confirm it scrolls back to the names. Do not type/save changes; discard/reset if needed.
2. **Hardware Back + in-screen Back**:
   - With keyboard open press Android hardware Back once: should dismiss keyboard (not exit app). Press hardware Back again with no unsaved changes: returns to Settings. Re-enter Edit profile and verify in-screen Back returns to Settings.
3. **Smoke only**: Settings shows owner options; Business -> Staff roster shows phones in `+63` format with a separator before active assignment count (e.g. `+639171234576 · 0 active assignments`); no need to open every screen.

## Report
Use about 20 actions. Write `results/p-role-owner/report.md` + `findings.json` with screenshots, steps, observed vs expected, severity, score /10. Explicitly state whether focus switching kept both fields visible, hardware Back behavior, and roster phone separator.
