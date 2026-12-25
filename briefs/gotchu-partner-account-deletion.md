# Gotchu Partner - Account deletion focused QA

Read `AGENT_BRIEF.md` first for tools, action budget, and `results/<persona>/report.md` + `findings.json`.
You are testing the **Gotchu Partner** Android app on the shared TEST environment. English (`en-PH`).

## Account / environment

- Use ONLY your persona's `test_phone`, `test_email`, and `business_name`; never real data.
- OTP code is `123456` (no SMS). Test-phone registrations are auto-KYC-approved by the backend.
- This run tests ONLY the provider account-deletion and fresh-reincarnation changes plus the partner app's local session/cache cleanup. Do not test unrelated booking/chat/call flows.
- Your test phones (`+639171234571` for `p-del1`, `+639171234572` for `p-del2`) may already hold a clean setup provider account from the previous focused run (`Deletion Probe Partner One Fresh` / `Deletion Probe Partner Two Fresh`). Sign in with OTP `123456`: if the dashboard opens, treat that signed-in business as the OLD account for this test; if registration opens instead, register with your `business_name` and treat that as the OLD account. Record the old business name before deleting.
- Locations: use `City of Tacloban`, `Leyte`, `Eastern Visayas`, `6500` and test coordinates `11.2441, 125.0039` when asked.
- Create your synthetic test images with `adb shell screencap ...` only if a document/photo slot asks for a file; never use real documents. Registration should auto-approve; if it says under review, record it as a test-setup blocker and stop. If the camera-only Personal Valid ID step fails with an emulator/Expo camera intent error, retry once; if it still cannot open, record that as Test setup and still finish reporting the deletion/success-screen checks that occurred before re-registration.
- Do not leave old provider data behind: after deletion, re-register on the same phone with a NEW distinct business name (e.g. old business name + ` Fresh`; update any brief reference if the app asks). Never expect the old business/profile/service/listings/notifications/wallet/jobs to return.
- Use `python3 scripts/android/screen.py` for screenshots and bounds; tap controls at their centre. Do not report known Pixel 5 Android 12 bottom-node dump clipping artifacts as UI bugs; verify visually.

## Mission (create provider -> delete -> fresh same-phone provider)

1. **Fresh provider registration (old account)**
   - Launch the app. Register with your test phone + OTP `123456` and persona details/business name. Complete the required business profile fields (use Tacloban test address above; skip optional document uploads if the test-phone flow does not require them; if it asks, use synthetic screenshots only).
   - Confirm the storefront/partner home opens and auto-approved (not "Under review"). If possible and quick, create one simple service with a distinct test name (e.g. `Deletion Probe Service 1` / `2`) and save it. Record the old business name, owner name, and any service/wallet/activity state. Take a screenshot.
2. **Delete screen validation + cancel**
   - Open Settings -> Delete account (find the exact label/location; record it).
   - Try submitting with missing/wrong confirmation text; verify it is rejected without deleting.
   - Tap Back/Cancel once and verify the provider account still works (Home/storefront still opens, business data still present).
   - Return to Delete account.
3. **Confirm deletion**
   - Enter the exact confirmation (`DELETE` / required text) and complete any required PIN/security/secure-action step (fresh setup is OK; report if blocked).
   - Confirm deletion. Verify a visible success confirmation renders (e.g. Account deleted / Your account and its data have been removed, with a Done button), take a screenshot, then tap Done and verify you land at sign-in/onboarding.
   - Try Android Back; force-stop and relaunch the app. Verify no old partner session/business/service/notification/wallet data is restored and you are at sign-in/onboarding (not the old dashboard).
4. **Same phone OTP -> brand-new provider**
   - Request OTP for the same phone, enter `123456`.
   - Expected: app treats you as a brand-new provider/user (registration/business setup), NOT the old partner dashboard. If it opens the old business/home with old name/service/data, stop and file a Blocker.
   - Register a NEW distinct business name (different from the old one; e.g. append `Final`), persona name/email, complete required fields and finish auto-approved registration.
   - Verify the new workspace is clean: new business name, no old service/listings (Storefront/Jobs empty), Wallet ₱0.00 with no old ledger/earnings, Activity/notifications empty, Business profile has no old address/photo/documents/bank, no old staff/invites. Take screenshots of key checks.
   - Confirm the new provider Home/Storefront navigation works without crashing.
5. **Report**
   - Write `results/<persona>/report.md` with: old business/user identifiers/names, exact delete path, validation/cancel result, success copy, post-delete/relaunch behavior, same-phone OTP behavior, new business name, each clean-state check (storefront/jobs/wallet/activity/notifications/business/documents/staff), screenshots/bounds, and any stale data, false success, crash, wrong copy, or confusing wording. Note delays honestly.
   - Write `results/<persona>/findings.json` in the required format. File findings only for real defects/regressions; label environment/test-setup issues separately. Finish both files before budget ends.
