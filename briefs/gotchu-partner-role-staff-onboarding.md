# Gotchu Partner - role QA: staff onboarding (p-staff1 / p-staff2)

Read `AGENT_BRIEF.md` first for rules, tools and report format. Test app: Gotchu Partner, Android, English (en-PH), shared test environment. Ignore dark-theme findings (deferred).

## Account
- The owner of **Ben's Agent Home Services** has invited your phone as **Staff**:
  - `p-staff1`: phone `+639171234594`, first name `Role`, last name `Staff1`, email `role.staff1@example.com`
  - `p-staff2`: phone `+639171234595`, first name `Role`, last name `Staff2`, email `role.staff2@example.com`
- Sign in with your persona phone and OTP `123456` (no SMS). Do NOT create a business or delete any account.
- If the app opens staff registration/complete-profile, enter the name/email above and upload a synthetic personal valid ID:
  - Emulator gallery may be empty. Create synthetic test images first if needed: `adb shell screencap -p /storage/emulated/0/Pictures/test-doc-1.png` then `adb shell am broadcast -a android.intent.action.MEDIA_SCANNER_SCAN_FILE -d file:///storage/emulated/0/Pictures/test-doc-1.png` (camera capture is also fine if the app only offers the camera).
  - Never upload real IDs.
- No jobs have been assigned to you yet in this stage (empty staff state is expected).

## Mission
1. **Complete onboarding/sign-in** until you reach the staff landing (Staff Dashboard / Jobs or equivalent). Record whether the invite was recognized automatically or you had to enter anything.
2. **Role surface check**:
   - Confirm bottom tabs/navigation only expose staff-allowed areas (jobs/dashboard, chat, notifications if present).
   - Business, Wallet and owner/manager settings must be absent or blocked. If any visible menu/link/profile action opens Business, Analytics, Reviews, Staff roster, earnings, wallet, cash-in, withdraw, linked payouts or settlement reports, capture it and report as a bug.
   - Check profile/settings that are visible to staff contain no business financial data, bank details, other staff phone numbers/emails/IDs, or customer data beyond your own.
3. **Empty state**: Jobs/dashboard should show no assigned jobs and no stale jobs from other people. Notifications (if any) must not expose customer, financial or other-staff data.
4. Do not accept/assign jobs, invite anyone, or change business settings.

## Report
Use about 30 actions. Write `results/<persona>/report.md` + `findings.json` with screenshots, exact steps, observed vs expected, severity, score /10. If onboarding is blocked, capture the exact message and report it as a blocker/test setup issue.
