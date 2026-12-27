# FULLQA follow-up focused - p-qa-new (partner 2A)

Read `AGENT_BRIEF.md` and `briefs/full-qa/runtime-state.json` first. Use only test data from that file. Sign in with `+639171234602` and OTP `123456`; accept Privacy Policy/legal re-consent if prompted. Never use production. Capture screenshots; separate product bugs from fixture/harness blockers.

## Account
- App: partner; phone `+639171234602`; role NEW provider B6 (`FULLQA New Provider`), profile `43445d76-ea01-4686-8837-6bb38a75df63`, currently REJECTED for ADDRESS + documents.
- Invited staff phone is `+639171234613` (fresh B6 STAFF invite pre-seeded).

## Mission (partner 2A)
1. Rejected state/address: after app loads rejected application, open Fix application/reupload; confirm flagged Address opens a real Business address editor (not coverage selector). Edit street/barangay/city/province/region/ZIP; test a blank/invalid city or province shows validation/save error, then save a valid corrected address; confirm application stays REJECTED and updated address persists on reload. Verify flagged-only profile edit does not demand non-flagged photo/cover/tagline/description.
2. Documents + resubmit: upload corrected synthetic docs from emulator Pictures/Download picker (seed_test_docs files); verify files visible. Before saving the corrected Address, Resubmit should be blocked with a clear "Fix your address first" message; after saving Address, Resubmit should flip to PENDING/under review. After resubmit, admin approval is auto-queued in the test stack: wait/refresh Home up to ~3 minutes until the application shows approved/live. Do NOT fake approval and do NOT accept the staff invite while the business is still PENDING.
3. Sign out: from Settings sign out; verify immediate redirect to unified auth phone entry, no stale Home/tabs flash or back into protected screens.
4. Invite 613: only after B6 is approved, sign in with `+639171234613` and OTP `123456`; verify invite resolves to B6/STAFF without a second unexplained Verify code; complete staff registration; land on staff Home. Verify staff Home loads without "Could not load jobs" error and Settings shows Business = FULLQA New Provider (not "Staff") with the staff member name; then sign out again, and verify sign-out is immediate.
5. Support/tickets/AI/legal/settings: open support chat; send a question with keyboard Enter and verify Use AI returns a real answer or truthful "AI support is unavailable / No support case was created" copy and never silently queues human (no "Human support requested" banner/queue). Open ticket create: keyboard/insets keep description/Send/footer visible, validation clears on edit; type a Subject, tap Cancel -> Save draft, verify My tickets shows a "Saved draft" card with the subject, reopen it and confirm the subject is restored, then discard or submit so no draft remains; after submitting verify the draft disappears. Check partner Disputes entry reachable from Help/Jobs/filter. Check Settings accessibility/language/Terms/Privacy entries and legal v3 dates.
6. App Links: run `adb shell pm get-app-links com.gotchu.partner.v1` if shell access available; record assetlinks verification state. Check call/support copy for staff vs owner where visible.

## Reporting
Use about 90-120 actions max; stop after two blockers or scope complete. Write `results/p-qa-new/report.md` and `findings.json`; mark each numbered item PASS/FAIL/BLOCKED with evidence.
