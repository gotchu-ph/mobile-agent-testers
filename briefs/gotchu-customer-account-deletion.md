# Gotchu Customer - Account deletion focused QA

Read `AGENT_BRIEF.md` first for tools, action budget, and `results/<persona>/report.md` + `findings.json`.
You are testing the **Gotchu** customer Android app on the shared TEST environment. English (`en-PH`).

## Account / environment

- Use ONLY your persona's `test_phone` and `test_email`; never real data.
- OTP code is `123456` (no SMS). Test-phone accounts are auto-KYC-approved by the backend.
- This run tests ONLY the account-deletion and fresh-reincarnation changes. Do not test unrelated booking/chat/call flows.
- Your test phone (`+639171234591` for `c-del1`, `+639171234592` for `c-del2`) already has a clean test consumer account from setup. On first launch, sign in with your phone + OTP `123456`; if the app instead opens registration, register once with your persona details and continue. That signed-in account is the OLD account for this test. Record the name you see before deleting (expected old setup names include `Fresh Account` / `Fresh Wallet` or whatever you registered).
- A fresh registration after delete uses the same phone but a brand-new identity. Never expect old profile, wallet, bookings, Activity, notifications, vouchers, addresses or blocks to return.
- Use `python3 scripts/android/screen.py` for screenshots and bounds; tap controls at their centre. Do not report known Pixel 5 Android 12 bottom-node dump clipping artifacts as UI bugs; verify visually via screenshot.

## Mission (delete old account -> fresh same-phone account)

1. **Sign in / old account state**
   - Sign in with test phone + OTP `123456`. If a registration screen appears, register with your persona (`test_email`, test name) and note that.
   - When Home opens, record the current profile name/email if visible. Optionally open Profile/Settings to confirm the old account is usable. Take a screenshot.
2. **Delete screen validation + cancel**
   - Go to Settings -> Delete account (find the exact label/location; record it).
   - Try submitting with the confirmation text missing or wrong (e.g. `delete` / `DELETE?` / empty) and verify it is rejected without deleting.
   - Tap Back/Cancel once and verify the account is still signed in and data intact (home/profile still opens).
   - Return to Delete account.
3. **Confirm deletion**
   - Type exactly `DELETE` (or the app's required confirmation) and complete any required security/PIN/secure-action step (fresh setup is OK; report if blocked).
   - Confirm deletion. Verify you see the success state and are returned to sign-in/onboarding; take screenshots.
   - Try Android Back; force-stop and relaunch the app. Verify no old session/profile/wallet/activity is restored and you are at sign-in/onboarding (not the old Home).
4. **Same phone OTP -> brand-new account**
   - Request OTP for the same phone, enter `123456`.
   - Expected: app treats you as a brand-new user (registration/profile setup), NOT the old account. If it opens Home directly with old name/data, stop and file a Blocker.
   - Register a NEW distinct name/email (e.g. old name + ` New`, `del.<persona>.new@example.com`; use your persona email if you prefer). Complete registration.
   - Verify Home/Profile shows the NEW name/email and fresh state: Wallet balance ₱0.00 / no old wallet activity, Bookings empty (no old booking history), Activity/notifications empty (no old notifications), Profile has no old addresses/photo/KYC or old accounts, Settings Blocked accounts empty, Vouchers empty/fresh (no old assigned vouchers; shared public offers are not old data). Create/record screenshots of each check.
   - Confirm the new account can use basic Home navigation without crashing.
5. **Report**
   - Write `results/<persona>/report.md` with: old account identifier/name (do NOT write full phone in chat/report? test phone is fine in report), exact delete path, validation/cancel result, success screen copy, post-delete/relaunch behavior, OTP/registration behavior, new name/email, each empty-state check (wallet/bookings/activity/notifications/addresses/blocked/vouchers), screenshots/bounds of buttons, and any stale data, false success, crash, wrong copy, or confusing wording. Note delays honestly (e.g. if Activity needs a pull-to-refresh, record that).
   - Write `results/<persona>/findings.json` in the required format. File findings only for real defects/regressions; label environment/test-setup issues separately. Finish both files before budget ends.
