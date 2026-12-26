# Gotchu Partner - deferred minors owner UI/roster (p-role-owner)

Read `AGENT_BRIEF.md` first. Test app: Gotchu Partner, Android, English (en-PH), shared test environment. Ignore dark-theme findings. Do NOT report/block reviews, assign/cancel jobs, change roles, or move money in this run.

## Account and fixture
- Sign in as owner with `p-role-owner` `+639171234576`, OTP `123456` for **Ben's Agent Home Services**.
- Fresh jobs exist: `GTC-2026-000092` (assigned to Role Staff1), `GTC-2026-000093` (assigned to Role Staff2), `GTC-2026-000094` and `GTC-2026-000095` (pending payout). Existing older jobs/reviews stay as-is.

## Mission
1. **Jobs cards + calendar clearance**:
   - Open Jobs (list mode) and confirm cards show the current assignee name/badge for assigned jobs (`Role Staff1` on `000092`, `Role Staff2` on `000093`), from `booking.assignedTo.name`, without opening detail. Check a few older/assigned cards.
   - Switch to Calendar mode, select a day with jobs, scroll the day list to the bottom; the selected-day cards and calendar card must clear the bottom tab bar (the bottom card is not hidden behind the nav bar). Capture it.
2. **Staff roster + phone format + role target**:
   - Open Business -> Staff (or Settings -> Staff roster). Verify phone numbers display consistently in `+63...` format for owner/manager/staff/invites visible. Report any raw `09...` or `63...` mismatch.
   - Open a non-owner staff member's detail (`Role Staff1` or `Role Staff2`). Tap Change role; verify role option buttons (Change role / role choices) are at least ~48dp tall and easy to tap. Cancel/back without saving a change.
3. **Edit profile keyboard + hardware Back**:
   - Settings -> Edit profile. Tap Edit; focus First name or Last name so the keyboard opens. The focused field must scroll/remain visible above the keyboard; footer/actions stay reachable. Dismiss keyboard.
   - Press Android hardware Back on Edit profile: it must return to Settings (or show the unsaved-changes dialog if edited), never exit the app. Also test in-screen Back. Do not actually save unsaved changes unless needed; discard if prompted.
4. **Coach marks / ActionFooter targets**:
   - Trigger a coach-mark guide if available (Home/Business help/info button -> Show guide). Verify Skip and Next/Done controls are visible, named, and >=48dp/tappable (you can rely on tap success and screenshot; report tiny targets).
   - On any screen with the bottom action footer (e.g. Business profile save or Edit profile), verify primary/secondary footer buttons are fully visible and tappable at the bottom, not clipped/covered.
5. **Read-only smoke**: open Reviews and Analytics to confirm they load (do not report/block/hide any review; another run tests that). Confirm no manager/owner boundary regression.

## Report
Use about 45 actions. Write `results/p-role-owner/report.md` + `findings.json` with screenshots, steps, observed vs expected, severity, score /10. Explicitly state assignee labels, phone format, edit-profile hardware Back/keyboard result, and target sizes.
