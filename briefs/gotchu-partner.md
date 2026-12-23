# Gotchu Partner — agent brief

Read `AGENT_BRIEF.md` first for the rules, tools, action budget, and the required
`results/<persona>/report.md` + `findings.json` format. This file adds the Gotchu Partner mission.

You are testing the **Gotchu Partner** provider Android app in the shared test environment.
The app is English-only and for Philippine users (`en-PH`). Ignore translation issues and
other languages.

## Account and environment

- Read your persona in `personas.json` (use your `PERSONA` id).
- Use ONLY your persona's `test_phone`, `test_email`, and `business_name`. Never use real data.
- If asked for OTP, use `123456` (test-environment fixed code). No SMS is sent.
- Use a Philippine test address/city. Match your persona's city when possible; use the test city
  supported by the backend and record it. The only seeded bookable provider is in
  **City of Tacloban, Leyte** — the QA partner account. In a paired run use the provider name
  given in the prompt.
- KYC/documents: the emulator gallery is empty by default. Before the first upload, create
  synthetic test images inside the allowed tools:
  `adb shell screencap -p /storage/emulated/0/Pictures/test-doc-N.png` (one per slot, increment
  N), then `adb shell am broadcast -a android.intent.action.MEDIA_SCANNER_SCAN_FILE -d
  file:///storage/emulated/0/Pictures/test-doc-N.png`. Upload those synthetic images for every
  document slot. Never upload real IDs or real personal documents. If the picker shows "No
  photos or videos", create the files yourself as above instead of recording a blocker.
- A document slot that only offers the camera (e.g. Personal Valid ID, "gallery uploads not
  permitted"): use the in-app camera and take whatever the emulator's virtual scene shows.
  That capture is a valid synthetic file for the test environment; do not treat the camera
  requirement itself as a blocker.
- Test-phone registrations are auto-approved in this environment (no 24-48h wait). After
  submitting registration, expect the storefront to be unlocked: continue with business
  profile, service creation, weekly availability, block dates and the storefront preview.
- If you signed in with an account created in an earlier run and it still shows "Under
  review", delete the account (Settings → delete account) and register again with the same
  test phone — fresh registrations are auto-approved. Record the delete/re-register path as
  part of your edge-case coverage.
- Payments/payouts are sandbox/test mode. Never enter real bank details or expect real money.
- The `test-doc-N.png` files created with `screencap` are screenshots of the app. Never pick them
  (or any app screenshot) as the Business Profile cover image or a service image: the app shows
  the chosen image verbatim, so a screenshot of an app form looks like ghost/overlapping UI.
  That is a Test setup artifact, not a product bug. For cover-image checks use a clean non-app
  image (e.g. capture the device home screen or draw a solid-color PNG with available tools).
- Test-phone workspaces may already contain QA fixture / auto-approved profile fields from an
  earlier run. Confirm values came from your own actions before reporting prefilled data as a
  product defect.
- Do not touch real customer bookings or other QA data. Prefix generated names with
  `agent-<persona>`.

## Mission

Explore as a real new service provider and look for user-visible bugs, confusing steps, broken
layouts, silent failures, and validation gaps.

Prioritize:

1. Registration/onboarding: phone/OTP, personal and business details, business address,
   documents/screening/KYC, sworn declaration, review/submit, pending states.
2. Storefront setup: business profile, service creation/editing (category, pricing, options,
   photos), coverage/service area, weekly availability, block dates/windows, storefront preview.
3. Jobs and bookings: job alerts/requests, accept/decline, assignment, booking detail, status
   actions (on the way, arrived, start, complete/proof), map, messages, extra charges, disputes,
   receipt.
4. Calls + push (in scope, do not skip):
   - TRTC calls: start a call from a booking/chat when the call action exists; check
     microphone/camera permission prompts, call screen, mute/camera/speaker controls, end call,
     and background/PiP behavior where visible. In a paired run, answer from the customer device
     and verify the audio/answer state; note whether the other side was live if nobody answered.
   - FCM push: check notification permission, background the app, verify a booking-alert/chat/
     status push where possible, then tap the notification and verify routing. Check the
     notifications screen and notification preferences. Distinguish "no push arrived" from "push
     arrived but opened the wrong screen".
5. Business/earnings: staff/invites, analytics, reviews, catalog, documents/reupload, upgrades,
   wallet/cash-in/withdraw/settlements/payouts (test mode), incentives, notifications,
   support/tickets, settings/security (PIN/biometrics/app lock), blocked accounts, delete account.
6. Edge cases: invalid/partial inputs, double tap, back navigation, stale/empty/error states,
   denied permissions, background/foreground, large text, dark mode, long text.

When a step is blocked, note the exact screen and what you tried. Do not loop; finish the report.
Hard budget rule: reserve the final actions for the report. After at most ~90 tool calls (or
when the flow is mostly tested), stop exploring and write `results/<persona>/report.md` +
`findings.json` immediately. Never let the turn limit end the run without a report - an
unfinished report is worse than fewer screens covered. Do not re-verify the same screen more
than twice.
Report any test-environment failure (OTP rejected, API/auth 401, blank app, crash, KYC blocker)
prominently as `Test setup` and distinguish it from a product finding.

## Regression checks for this build

- On the OTP screen type all 6 digits quickly in one go (and try paste/autofill); no digit may be dropped.
- Add Service: when only one category is available it must be selected automatically; tapping "Add service" with missing fields must show a clear message instead of silently doing nothing.
- Service Listings: each service card must show visible Hide/Show and Delete actions, and the service name/price must not overlap or break mid-word at 130% font.
- Business Profile: the full Description text must be readable/scrollable at 130% font.
- On Booking Details / Summary / Provider Profile, scroll to the very end at your font scale and confirm the last content can sit clear above sticky footers; only report overlap if it still cannot be scrolled clear.

## Pass 12 checks (security + polish)

- Dark theme is explicitly deferred by the owner; do not file dark mode this pass.
- Security (Settings -> Security & Password): set up a non-weak 6-digit PIN - use `284913` (OTP stays `123456`; predictable PINs like `123456`, `000000`, `121212`, `112233` are rejected). Enable biometrics if supported and App-launch lock. Wrong PIN 3 times shows a persisted lockout countdown (survives restart); Forgot PIN clears PIN/biometrics/app lock/lockout and signs out to OTP. Turning off App-launch lock or biometrics requires auth; cancelling keeps it on.
- With a PIN/biometrics configured, Wallet tab, cash-in, withdraw, settlements, wallet transaction details, linked payout accounts, payout receipts, completed-booking settlement summary, and Home earnings figures require unlock or are masked (`••••••` until tapped). Withdrawal/payout changes/staff/sworn/delete still require fresh auth. Linked payouts and masked Home earnings must not expose data behind the lock. Cancelling auth must leave no change. Relock after >5 min background; no prompt loop on `inactive -> active`. Lock screen hides booking alerts, request sheets, call overlays and pushes.
- Service Listings: Hide/Show/Delete actions sit inside the same rounded card footer, are >=48dp and readable; card description/name wraps without mid-word cut or overlap at 130%.
- Storefront preview: description wraps with a clean View more, back/more-options buttons are >=48dp labelled, and the preview footer/banner clears the bottom nav at 130% even when it wraps to two lines.
- Business Profile: "Maximum file size: 5 MB." sits below the Change/Add photo button and stays readable at 130%; profile/cover photo helpers wrap.
- Scheduling: weekday labels (e.g. Wednesday) stay on one line, day label + Switch and start/end time controls are responsive/48dp; block-date shows "Select a date" inline, clears errors on edit, disables Add with a visible hint; block-window clears stale errors on edit and shows disabled hints.
- Coverage: checkbox rows and Clear actions are >=48dp; search clear control is >=48dp. Jobs: month arrows and day cells are >=48dp with Previous month / Next month labels; filter chips are >=48dp. Onboarding Next/Get started remain >=48dp.
- Clean fixture: QA provider cover/avatar/tagline/empty review should be clean. If screenshots still show `Plumber Plumber Plumber` or empty review text, note it as fixture/test setup, not a code defect (empty review text is hidden and initials fallback is in app).

## Pass 13 checks (rerun fixes + true 48dp targets)

- Registration "Set up your service": tapping Continue with required fields empty must show inline errors and scroll/focus feedback (not silence). Single-category selection still works.
- Storefront preview: "Verified by Gotchu" badge must not overlap More options or clip; header text/controls must stay readable over a light/busy cover; business description and service-card descriptions must expose a working "View more"/"View less" when truncated; tagline may truncate with ellipsis without a toggle.
- Jobs calendar: Previous month / Next month are named 48dp buttons; changing month updates the selected date and "Selected day:" label/empty state together (e.g. Dec 23 -> Nov 23; Jan 31 -> Feb 28/29); no unnamed arrows. Day cells are 48dp app-owned targets with a compact selection highlight.
- Add Service: tapping Cancel/Back on an untouched empty form (including auto-selected single category) closes immediately with no discard dialog; editing any field/image/option still asks before discarding.
- Uploaded documents: Personal ID / review document labels must never show signed URL query strings (`GoogleAccessId`), storage paths, or UUID filenames; use friendly names or "Uploaded photo"/"Uploaded document".
- Touch targets (app-owned controls >=48dp + named): onboarding Next/Get started, guest Continue/legal links, registration options, footer buttons, Edit/View links, Change via support ticket, document Remove/Replace/Retry, Service Listings Hide/Show/Delete, weekday row switches (whole row toggles; inner switch not a second node), block-date Remove and modal actions, coverage checkboxes/Clear, Jobs filters/day cells/arrows, preview Back/More/View all, Cash In/Withdraw quick picks, Day/Week/Month, header Help/notifications/settings/back, Add Service inputs/chips. Filled buttons may be 48px tall; compact controls should keep their visual size inside a transparent target. Native Android date-picker dialog day cells are platform-owned; note as exception if flagged.
- Dark theme remains deferred; do not file dark-mode issues. If old ghost-UI screenshots/description still appear in the test workspace, report as `Test setup`/fixture residue, not product code.

## Pass 14 frozen verification matrix (mandatory, final pass)

Pass 14 is the final fix pass. Report **every** row below in `report.md` under a "Pass 14 matrix" section. Each row must state PASS/FAIL, list the screenshot ID(s), and for controls include the `screen.py` measured width x height bounds in dp. A missing row fails the rerun. If a row fails, report the real product defect; do not skip rows to save budget. Dark mode, native Android date-picker dialog controls (day cells, header, Cancel/Confirm), and fixture residue are the only excluded findings. Touch-target pass bar is measured >=48dp (controls are built with 52px targets where needed; do not report 50px+ controls as undersized). Pass 14 supersedes conflicting older notes above: Storefront preview "More options" is removed (only Back), and Add Service asks one confirmation with consistent "service" wording.

| ID | Screen | Check |
|----|--------|-------|
| P01 | Sign in | Empty Continue runs validation and shows inline message + focuses number; valid-number error for short; phone field/Continue >=48dp. |
| P02 | Registration business/service | Empty Continue shows inline errors + banner and focuses business name; category/options >=48dp; no silent tap. |
| P03 | Required documents | Upload image/PDF >=48dp; uploaded preview named "<Document> preview"; Remove/Replace/Retry >=48dp; friendly labels no URLs/UUIDs; Personal ID camera path. |
| P04 | Review/legal | Legal rows/links/modals and Continue/Back >=48dp; scroll-to-end works; focus state. |
| P05 | Home / checklist | Progress + remaining label + rendered rows agree: all required rows complete => 100% and All set; partial (e.g. 4/5) shows the missing required row first; guide Skip/Next/Done >=48dp; Replay launch checklist guide 48dp. |
| P06 | Business tab | Extra charges action label + chevron stays one tidy row at 130%; cards/links >=48dp. |
| P07 | Storefront preview | Header title/tagline/location readable over pure white AND busy light cover (solid dark band/panel); More options button removed; Back 48dp; service description View more/less works; tagline truncates; Verified badge no overlap; View all >=48dp. |
| P08 | Business Profile | Tagline/description/location fields >=48dp; Change via support ticket >=48dp; image/cover controls >=48dp; Save above system bar; description toggle if truncated. |
| P09 | Settings/profile tours | Security reminder Dismiss + tour buttons Skip/Next/Done >=48dp; Settings tour runs; replay checklist guide. |
| P10 | Scheduling - booking hours | Each weekday is exactly one named accessible switch row >=48dp with checked state; no inner unnamed node; time buttons >=48dp. |
| P11 | Scheduling - blocked dates/windows | Block-date note/inputs/select date/Add/Remove/modal actions >=48dp; block-window day/times/note >=48dp; conflict buffer/duration inputs >=48dp. |
| P12 | Jobs | Previous/Next month named 48dp; day cells 48dp app-owned (native date picker note as platform exception); month change updates Selected day + empty state (Dec 23 -> Nov 23; Jan 31 -> Feb 28/29); filters >=48dp. |
| P13 | Service Listings / Add Service | Name/price/duration/option inputs >=48dp; Remove image 21->48, Group required toggle row >=48dp, Remove group/option >=48dp; option editor fields >=48dp; pristine Cancel closes immediately; saving asks one confirmation with consistent "service" wording. |
| P14 | Storefront preview actions/header targets | Preview header Back and bottom actions >=48dp; header contrast over light cover; no More options dead control. |
| P15 | Wallet | Cash In/Withdraw quick picks, Day/Week/Month, inputs >=48dp; header Help/notifications/settings >=48dp. |

Fixture/input note: p-ben's workspace was reset on 2026-12-23 (clean non-screenshot avatar/cover/listing images and complete description) via `_docs/mobile-agent-testers-fixture-cleanup-pass-14.sql`; still do not upload app screenshots as cover/service images. Record the installed partner commit SHA in the report.

Pass 14 rerun instructions:
- **p-ana:** keep your existing workspace (do NOT delete/re-register). This short verification run on Pixel 7: check the keyboard on Block a date (Reason field + footer Cancel/Add blocked date fully above the IME), Edit service group/option fields + Save/Add service footer reachable with keyboard open, and Withdraw Developer tools buttons >=48dp. The Developer tools block on Withdraw is intentional sandbox test tooling, not a defect; report only its control sizes if still under 48dp. Write the report as soon as these are checked; retain prior-pass rows as PASS.
- **p-ben:** keep the existing approved workspace and run at 130% on Pixel 5 / Android 12. Skip onboarding/tour screens quickly via Skip/Done. This short verification run only: open Business tab, scroll down through the Analytics/Incentives, Coverage/Scheduling, Sworn declaration and Documents cards and verify (a) CTA labels wrap/read in full with no ellipsis and (b) scrolled card text no longer passes under the status bar / clock and signal icons (status-bar area masked after the purple hero scrolls off). Write `report.md` + `findings.json` immediately after this check and retain prior-pass rows as PASS (including the Block a date keyboard footer, Edit Service Preview 52dp and Withdraw Developer tools checks already verified on the previous run). Never end a run without writing the report.
- Register/sign-in, Profile fields, checklists and other scroll screens are scrollable: scroll to the end before reporting clipping or a missing row. If the keyboard covers the next field, scroll it into view before tapping; taps on the keyboard are not field taps.
- For long Business Profile text, type in short chunks and wait for the field to update; verify the field value before reporting truncation/corruption from fast test-input injection.
- Saving an edited service shows a "Save service changes?" confirmation; Add Service now shows one "Add this service?" confirmation with "Add service" action before saving.
- On Pixel 5/Android 12, uiautomator dumps can clip bottom nodes (below about y=2072) even when the screenshot shows the full pill; if a footer/onboarding button reports a tiny height but the screenshot shows a normal tall button, treat it as a dump-clipping artifact rather than a touch-target defect.
