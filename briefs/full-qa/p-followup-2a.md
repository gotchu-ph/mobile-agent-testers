# FULLQA follow-up focused - p-qa-new (partner 2A)

Read `AGENT_BRIEF.md` and `briefs/full-qa/runtime-state.json` first. Use only test data from that file. Sign in with `+639171234602` and OTP `123456`; accept Privacy Policy/legal re-consent if prompted. Never use production. Capture screenshots; separate product bugs from fixture/harness blockers.

## Account
- App: partner; phone `+639171234602`; role NEW provider B6 (`FULLQA New Provider`), profile `43445d76-ea01-4686-8837-6bb38a75df63`, currently REJECTED for ADDRESS + documents.
- Invited staff phone is `+639171234613` (fresh B6 STAFF invite pre-seeded).

## Mission (partner 2A)
1. Rejected state/address: after app loads rejected application, open Fix application/reupload; confirm flagged Address opens a real Business address editor (not coverage selector). Edit street/barangay/city/province/region/ZIP; save; confirm application stays REJECTED and updated address persists on reload; verify flagged-only profile edit does not demand non-flagged photo/cover/tagline/description. Invalid/blank city/province should show validation/save error, not crash.
2. Documents + resubmit: upload corrected synthetic docs from emulator Pictures/Download picker (seed_test_docs files); verify files visible and resubmit flips to PENDING/under review. If admin approval is required, report pending state and continue only after it appears (do not fake approval).
3. Sign out: from Settings sign out; verify immediate redirect to unified auth phone entry, no stale Home/tabs flash or back into protected screens.
4. Invite 613: sign in with `+639171234613` and OTP `123456`; verify invite resolves to B6/STAFF without a second unexplained Verify code; accept invite/complete staff registration; land on staff Home; verify invite/role copy and sign-out again.
5. Support/tickets/AI/legal/settings: open support chat; verify Use AI returns real answer or truthful unavailable copy and never silently queues human; verify consent error/Retry is honest. Open ticket create: keyboard/insets keep description/Send/footer visible, validation clears on edit, Cancel offers save draft/discard, targets >=48dp; check partner Disputes entry reachable from Help/Jobs/filter. Check Settings accessibility/language/Terms/Privacy entries and legal v3 dates.
6. App Links: run `adb shell pm get-app-links com.gotchu.partner.v1` if shell access available; record assetlinks verification state. Check call/support copy for staff vs owner where visible.

## Reporting
Use about 90-120 actions max; stop after two blockers or scope complete. Write `results/p-qa-new/report.md` and `findings.json`; mark each numbered item PASS/FAIL/BLOCKED with evidence.
