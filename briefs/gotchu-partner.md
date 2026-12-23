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

Pass 14 is closed. The frozen matrix below applies to Pass 14 closure personas (p-ana, p-ben) only. Pass 15 new personas (p-carlo, p-troll, p-hacker, p-rod) are exempt from re-running every P01-P15 row: cover only rows their Pass 15 mission directly touches, and focus budget on the Pass 15 instructions below. When a Pass 14 persona does run, report **every** row below in `report.md` under a "Pass 14 matrix" section. Each row must state PASS/FAIL, list the screenshot ID(s), and for controls include the `screen.py` measured width x height bounds in dp. A missing row fails the rerun. If a row fails, report the real product defect; do not skip rows to save budget. Dark mode, native Android date-picker dialog controls (day cells, header, Cancel/Confirm), and fixture residue are the only excluded findings. Touch-target pass bar is measured >=48dp (controls are built with 52px targets where needed; do not report 50px+ controls as undersized). Pass 14 supersedes conflicting older notes above: Storefront preview "More options" is removed (only Back), and Add Service asks one confirmation with consistent "service" wording.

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

## Pass 15 next-wave instructions (new personas only)

These instructions supersede the Pass 14 matrix for p-carlo, p-troll, p-hacker and p-rod. Do not spend budget re-checking all P01-P15 rows; cover only what the mission touches. Still use `screen.py` evidence for any layout/touch finding, and record the **actual device model, screen resolution, density, font scale and theme** in the report (so a profile fallback is visible). Report blockers/major/minor findings; triage cosmetic findings with screenshot IDs. Intentional sandbox/test tooling (Withdraw developer tools) is not a defect unless exposed outside test scope or unsafe by default. Dark mode, native Android date-picker controls and fixture residue are excluded. Always finish `report.md` + `findings.json` before the action budget ends.

- **p-carlo (fresh solo provider, stay available):** Use only `+639171234585` and business name `Carlo's Rush Home Fix`. Register or sign in; if the existing workspace is stale or blocked, delete/re-register with the same test phone. Complete the storefront cleanly (use a clean non-app image or solid color for cover/service images, never a screenshot), create at least one bookable service in Tacloban/Plumbing-compatible category, and publish weekly availability covering Tacloban and the current/next Manila-time (Asia/Manila, UTC+8) booking window so c-troll can find a near-term Rush slot. Do **not** delete the account, pause/hide the service, or book other providers; leave the workspace clean and AVAILABLE. Report the exact service name/price and availability days/times published, storefront visibility, and any setup blocker.

  **Focused rerun on partner `3b382a0`:** keep the existing Carlo's Rush Home Fix workspace (do NOT delete/re-register or pause availability). Short verification only: on Business Profile, tap the Description field (keyboard opens), dismiss the keyboard, tap Choose/Change cover image and pick an image; confirm returning from the picker does not reopen the keyboard or hide the cover preview, and the Save changes / Discard footer stays above any open IME (also verify the same footer clearance on the registration/Onboarding "Your information" step if you reach it). Scroll Coverage and confirm region checkbox targets report >=48dp (50x50) in `screen.py` bounds; open the Bank / e-wallet picker and confirm its Close target reports >=48dp (50x50). Retain p-carlo as Available and write `report.md` + `findings.json` immediately.

  **Focused rerun on partner `7e264b8` (also re-stage availability for c-troll):** keep the existing Carlo's Rush Home Fix workspace (do NOT delete/re-register). First, Scheduling → weekly booking hours: open all 7 days and set the widest feasible window covering the current Manila-time hour and the next several hours (e.g. 6:00 AM–11:00 PM, or 12:00 AM–11:59 PM if offered) with no blocked dates/windows, and save; confirm the storefront stays Verified and **Available** with Rush Plumbing Repair visible. Second, Wallet tab → Withdraw → Change payout account → Linked banks & wallets → tap Back; confirm it returns to the Withdraw screen with the form intact (not Settings). Write `report.md` + `findings.json` immediately after these checks, including the exact saved booking hours and that availability covers the current/near-term rush window.
- **p-troll (spam/rate limits):** Use `+639171234579` and business name `Troll's Agent Stress Test`, and you may use up to ~150 tool calls so spam caps finish (always reserve final calls for the report). **Test-account OTP exemption:** test phones are intentionally exempt from backend wrong-OTP lockout, so repeated wrong OTP codes returning the same invalid-code message is expected Test setup, not a product defect (resend cooldown still applies). Caps: about 5 OTP resends, 6 wrong OTP attempts, 5 repeated withdraw/submit actions, and 5 rapid repeats/double-taps on other buttons/forms. Stop at the first lockout/rate-limit, record the exact message and whether the screen stays usable; if a cooldown is shown wait at most that duration once, then record as Test setup if still locked. Report duplicate bookings/submits, silent failures, or broken state. Never use another account's phone or data.
- **p-hacker (black-box partner):** Use only `+639171234581` and business name `Hacker's Agent Security Test`, and you may use up to ~140 tool calls to cover the security checks and still finish the report. Stay strictly black-box on the device/UI/ADB: no API calls, DB/cloud access, or other accounts. Try app-lock/PIN bypass (if setting a PIN, use `284913`), back/deep-link leaks, malformed or very long inputs, repeated auth/OTP attempts, dev-tools exposure, stale session/relaunch, clipboard/notification privacy, and restricted payout/staff/staff-invite actions. Stop at a lockout or destructive dead-end, report exact steps, screenshots and impact, and distinguish intentional test tooling from a real bypass.
- **p-rod (plain-English partner):** Use `+639171234583` and business name `Rod's Agent Home Services`. Complete one core partner management task (business profile, service/availability, or wallet check) as a non-technical middle-aged user. Read every message and report unclear jargon, errors that do not say how to fix the problem, hidden next steps, or labels you had to guess. Keep one concise findings list; no need to cover unrelated matrix rows.

**Focused rerun on partner `31ea9b4` (p-troll):** keep your existing registered workspace. Wallet → Withdraw (no payout account linked) → tap the bottom "Link payout account" button once: it must open Linked banks & wallets (not focus the amount field or open the number keyboard). Tap Back to return to Withdraw. If quick and account deletion is available, optionally delete/re-register to reach Review & confirm and verify tapping Complete registration with Terms unchecked now shows a red inline error beside the Terms checkbox after scrolling there; otherwise skip and note not re-tested. Write `report.md` + `findings.json` immediately after.

**Focused reruns on partner `c52ba9e`:**
- **p-hacker:** keep your existing workspace/PIN `284913` and App-launch lock enabled. Force-stop/relaunch to the lock screen, press hardware Back twice: it must stay on the lock screen (no sign-out/OTP screen); unlock with PIN. Open Settings → Security: verify the App-launch lock row is one named accessible switch (e.g. "Require authentication on app launch" or App-launch lock title) with >=48dp (50dp) target, toggling the row works; Home Scheduling checklist description must read the full sentence. If budget allows, continue the remaining black-box checks (restricted payout/staff/invite auth prompts, background relock timer, notification/clipboard privacy). Write report immediately.
- **p-rod:** keep existing workspace. Verify Home locked availability pills now show a response naming remaining setup steps when tapped; Business Profile shows "Required before saving: ..." without "Every field is required" contradiction; tapping the Cover image tile opens the picker when editable (no hidden-only button); the plain-English copy changes (`Your name` on registration if reachable) don't confuse. Write report immediately.
- **p-troll:** use your existing sign-in if registered; otherwise complete registration quickly. Priority is the spam/rate-limit caps (OTP resends ~5, wrong OTP 6, withdraw/submit repeats 5, double-tap storms), then if fresh workspace check the Cover image tile is tappable and Service location shows only one Street address error. Report first lockout/limit and test setup notes; write report immediately.
- **p-carlo:** keep existing workspace Available with the same published hours (do NOT alter availability, delete or re-register). Verify Wallet → Withdraw → Change payout account → Linked banks & wallets → Back returns to Withdraw with form intact (not Settings). Confirm service storefront still visible, then write report immediately.

**Focused reruns on partner `654d001` (fresh build):**
- **p-troll:** keep existing workspace; you may keep the linked BDO test payout account from the last run. Short verification only: (1) Wallet -> Withdraw -> Add payout account: tap Save with empty fields to show the "Select a bank or e-wallet" banner, then choose a bank and type account holder/number; confirm the warning banner clears as soon as you choose/edit (not stuck on screen). Save once with valid test data and confirm the saved account shows with a success state, no stale "Select a bank or e-wallet" banner, and no duplicate account. (2) On Withdraw, tap the amount field so the number keyboard opens; confirm the bottom CTA (Link payout account / Withdraw) stays visible above the IME (or scrolls into view) and can be tapped. (3) With ₱0 available, type `100`; confirm the disabled Withdraw button shows a visible explanation above it (not silent). Write `report.md` + `findings.json` immediately after; no OTP resend spam needed this run.
- **p-hacker:** keep existing workspace/PIN `284913` and App-launch lock enabled. Short verification only: force-stop/relaunch to lock screen; confirm subtitle no longer says "or use biometrics" when biometrics are unavailable, hardware Back still stays locked. If budget allows, check remaining uncovered black-box items: fresh-PIN prompt on payout/staff-invite actions, malformed/long input on Settings/Profile fields, stale session after background >5 min relock, lock-screen notification privacy. Write `report.md` + `findings.json` immediately after; do not delete the account.
- **p-rod:** keep existing workspace. Short verification only: confirm Withdraw shows the clear disabled-amount explanation if you enter an amount above available balance and that the footer stays above the number keyboard; verify any remaining plain-English copy change on Business Profile/Linked payouts (no "Tagline" jargon confusion, clear validation). Write `report.md` + `findings.json` immediately after.

**Focused reruns on partner `311b867` (fresh build):**
- **p-hacker:** keep existing workspace/PIN `284913` and App-launch lock enabled. Primary check: open Business tab, press Android Recents/app-switcher, confirm the task card no longer leaks business/dashboard text (blank/redacted preview due to FLAG_SECURE); return to app and confirm it still works/unlocked. Settings -> Security: inspect `screen.py` element list and confirm the App-launch lock row exposes ONE named switch node (no duplicate "App-launch lock" + "Require authentication on app launch" actionable nodes). Also confirm Invite staff header top gap is fixed (normal header position). If budget allows, turn App-launch lock off and confirm Recents preview shows content again (flag cleared). Write `report.md` + `findings.json` immediately after.
- **p-troll:** keep existing workspace (do not delete). Verify linked payout replacement honesty: open Linked banks & wallets with existing linked account; confirm copy says one linked account (no "Add more than one"). Tap Add bank or wallet -> form title explains it will replace the current linked account and names it. Tap Account holder name/number: Cancel/Save account footer stays visible above keyboard while typing. Fill valid test details and tap Save -> confirm an explicit "Replace linked payout account?" dialog names current and new account; Cancel keeps existing account unchanged; tapping Replace (and auth if prompted) replaces only after confirmation, shows "Payout account replaced", and list shows the new account. Write `report.md` + `findings.json` immediately after; no OTP spam needed.
- **p-rod:** keep existing workspace. Short verification: Business Profile now labels "Short intro" and "Location shown to customers"; clear Short intro -> validation says "Short intro" (not Tagline) and clears on edit. Home checklist / locked Available dialog now say "Service area" instead of "Coverage" (Business tab card too). Check no cut/overlap at 115%, then write `report.md` + `findings.json` immediately.

**Focused reruns on partner `64834e2` (fresh build):**
- **p-hacker:** keep existing account/PIN `284913` (App-launch lock initially off is fine; turn on for test). Short verification: (1) Security screen `screen.py` tree: App-launch lock is ONE named checkable switch node (no duplicate clickable parent + child), tapping card title/header toggles it; Biometrics row and App PIN action row each expose one actionable node (no duplicate parent card node). (2) FLAG_SECURE sync: enable App-launch lock (with PIN if needed) -> Recents card redacted; toggle OFF with PIN -> WITHOUT relaunch, Recents/screenshot shows app content immediately; toggle ON -> Recents redacted immediately; final state leave lock ON or OFF as you found, no deletion. (3) Biometrics-unavailable copy on App-launch lock description says PIN only ("Use your PIN to unlock Gotchu when you open it.", no "or PIN" with biometrics). (4) Add payout account: try account number `ABCD1234` -> rejected with clear error (digits only), and holder name >50 chars is capped/rejected; valid test digits still save. (5) Touch targets via `screen.py` >=48dp tall: Sworn Declaration Withdraw + Hide/Show steps; Edit profile Edit/Save header button, support links, View my requests. Write `report.md` + `findings.json` immediately after.
- **p-rod:** keep existing workspace. Short verification: Business Profile Displayed name helper reads plain wording ("The name customers see on your storefront. If you leave it empty, we show your business legal name."); support links say "Ask support to change business name"/"Ask support to change displayed name" and open support request flow; Home locked Schedule-only premature tap dialog explains what Schedule-only means and why setup steps are needed (not just "go Available"); Service area search placeholder fits in full at 115% (no "area" truncation). Confirm no cut/overlap at 115%, write immediately after.

**Focused p-hacker rerun on partner `4165151` (fresh build):** keep existing workspace/PIN `284913` (App-launch lock currently off is fine). Short focused verification: (1) Settings -> Security App-launch lock card: tapping the switch itself, the row title/description, AND the card heading must all toggle it (PIN prompt when turning off; Cancel stays unchanged). `screen.py` element tree must show ONE named checkable switch node for the card (content-desc "Require authentication on app launch", checked state) and NO duplicate clickable inner ViewGroup. Also confirm Biometrics row and App PIN action rows each expose one actionable node (no duplicate parent SectionCard node). (2) With lock ON, Recents task card is black/redacted. Toggle lock OFF with PIN: WITHOUT force-stop/relaunch, Recents/screenshot must show app content immediately (FLAG_SECURE cleared). Toggle ON again: Recents redacted immediately. (3) Force-stop/relaunch lock screen: no "Sign out" button (only Forgot PIN); Back stays locked; subtitle PIN-only with no biometrics promise. (4) If budget allows, spot-check previous two findings: Add payout account rejects letters in account number and caps holder name at 50 chars; Sworn Declaration Withdraw/Hide steps and Edit profile Edit/Save + support links + View my requests are >=48dp tall. Write `report.md` + `findings.json` immediately after; stop at first failure.

## Pass 16 instructions (rewards, referrals, permissions)

These supersede Pass 14/15 for p-rod and p-troll only. Record actual device/resolution/density/font/theme; use `screen.py` bounds for controls; finish `report.md` + `findings.json` before budget ends. Do not delete accounts or change fixture data from the app.

- **p-rod - active incentives (`+639171234583`, Rod's Agent Home Services, Pixel 5 Android 12 115%, light, ~100 calls):** Sign in existing workspace. Open Business -> Incentives (check Home manager preview too if shown). Expect the seeded quest cards, seasonal campaign with the fixture-verified `1/1 jobs` Complete state, and Rewards with the reached tier (`Tier 1`, ₱25, Ready to claim) + locked tier (`Tier 6`, Locked, not tappable). Tap reached reward -> "Claim reward" dialog naming tier/₱25 -> Cancel first (stays Ready to claim) -> reopen -> Claim; verify pending state cannot double-submit, success marks Claimed and tapping claimed card does nothing. Record Wallet balance before claim (fixture baseline `₱0.00`) and after: it must rise by ₱25 and ledger shows an incentive reward row (no stale balance); check Notifications for reward alert if present. Report unclear terms, cut/overlap, control bounds <48dp, or stale UI.
- **p-troll - paused incentives + partner permissions (`+639171234579`, Troll's Agent Stress Test, Pixel 7 Android 14 100%, light, ~140 calls):** First open Business -> Incentives: must show the "Incentives are paused" banner and the reached reward marked Locked/not tappable with no Claim dialog. Then permission matrix, restoring after each: (a) revoke fine/coarse location on `com.gotchu.partner.v1`, trigger Live location/location action; deny once -> fallback with Allow access/Open settings/manual continuation; blocked (`pm set-permission-flags ... user-fixed`) -> Open settings only; tap -> grant while using app -> return updates without relaunch. (b) On job booking detail with Live location, allow foreground first, revoke `ACCESS_BACKGROUND_LOCATION`; trigger "Keep sharing in the background", deny -> background-off guidance; blocked -> "Background sharing is off" + Open settings; grant all-the-time and return updates; stop sharing. (c) revoke CAMERA (+ media perms as applicable), photo action -> denied fallback with Gallery/PDF/Choose image alternate path; blocked -> Open settings -> return updates. (d) revoke `POST_NOTIFICATIONS`, Settings -> Notification preferences -> "Notifications are off" fallback with Open settings / Not now; app usable; grant -> return updates. (e) best-effort revoke `RECORD_AUDIO` and try call entry; if overlay appears verify mic fallback + End call; otherwise note single-sided unreachable. Inspect Settings -> App permissions rows/copy/status and Open settings. Before finishing clear permission flags (`pm clear-permission-flags ... user-fixed user-set`), grant permissions, verify with `dumpsys package`, stop sharing. Do not spam OTP/delete account.

**Focused partner reruns on `ab7f97a` (Pass 16):**
- **p-troll:** keep existing workspace (+639171234579). Verify in order: (1) Business -> Documents: revoke CAMERA, trigger Take photo, deny/set `user-fixed`; tap Open settings, enable Camera, Back to Documents -> stale "Camera access needed" card must clear automatically on return (no need to tap Take photo first). Confirm Choose PDF / Choose image / Take photo bounds are >=48dp tall. (2) Jobs -> open booking GTC-2026-000073 -> View details/Hide details target >=48dp tall. (3) Settings -> App permissions: no Photos row on Android, copy addresses Gotchu Partner and speaks to the provider/customer correctly, Settings steps name Gotchu Partner. (4) Settings -> Notification preferences after denying POST_NOTIFICATIONS once: Delivery health says "Not allowed" (not "Blocked in phone settings") while Allow access still prompts. (5) Business -> Incentives (still paused): Tier 1 shows 100% complete/Locked (matches 1 completed job), Rewards hint says rewards stay locked while paused. Restore permissions/flags; write report + findings immediately. Live location/background/call remain untestable with fixture — note as test setup.

**Focused p-rod rerun on partner `aabd18c` (active incentive claim + wallet ledger):** keep existing workspace (`+639171234583`). Fixture is active again: Business -> Incentives shows Tier 2 Ready to claim (₱25), Tier 7 Locked (₱100), seasonal campaign "Home repair season" Complete 1/1. Open Wallet BEFORE claim: Available is ₱25.00 (from the prior Tier 1 claim) and Transaction History / Earnings trends must now show the prior incentive reward row(s) and a non-zero earnings trend (not "You haven't earned anything yet") after refresh/refocus. Claim Tier 2 (Cancel first, then Claim) -> balance rises to ₱50.00, Transaction History shows a NEW Incentive reward +₱25 row (not duplicated), Earnings trends update, notification appears. Also verify Notifications "Mark all read" target >=48dp, scrolled Business and Wallet content is masked under the status bar (no text under clock), and plain-English incentive copy. Write report + findings immediately.

**Focused p-troll rerun on partner `aabd18c`:** keep existing workspace (`+639171234579`). Short verification: (1) Business -> Documents -> leave Title empty and no file, tap Submit for review -> expect an inline "Missing details" error naming a document title and a document file (not a silent no-op); type a title / choose a file clears it. (2) Jobs -> GTC-2026-000073 -> View details -> Service details: the pre-booking selection row must measure >=48dp tall and tapping toggles its chevron/rows. Write report + findings immediately; no OTP spam or other flows needed.

**Final focused partner reruns on `ccda1c3` (Pass 16):**
- **p-rod:** keep existing workspace. Fixture: Tier -> shown as Level 3 Ready to claim (₱25), Level 8 Locked (₱100), "Home repair season" Complete 1/1; Wallet baseline ₱50. First open Notifications: two existing reward rows are unread; tap "Mark all read" -> all rows become read, Unread labels and bell dot clear, and no error appears (if it fails, record visible error text). Then Business -> Incentives: claim Level 3 via dialog ("... will be added to your wallet."), confirm Cancel/Claim, balance ₱75, ledger shows new "Incentive reward — Level 3" row +₱25 and Total earned/trend updates; notification shows "Reward earned!" / "reward ... Level 3". Open Notifications and Mark all read again -> clears the new unread row. Confirm Daily streak reads "0 of 10 days". Write report + findings immediately.
- **p-troll:** keep existing workspace. Business -> Documents -> choose an image: preview filename must be a friendly "Selected image" (not a numeric cache filename) and "Remove selected document" must measure >=48dp tall/wide via `screen.py`. Jobs -> GTC-2026-000073 -> View details -> Service details: the pre-booking selection row is either static (no chevron, not tappable) when it has no extra details, or a >=48dp row that visibly toggles its chevron/rows; record which. Write report + findings immediately.

**Micro reruns on partner `ced47f7` (Pass 16 closeout):**
- **p-rod:** keep existing workspace. Open Business -> Incentives -> Seasonal campaigns: "Home repair season" must show progress label "1/1 jobs" (capped, not "2/1 jobs") and 100% Complete. Write report + findings immediately; no claim or other flow needed.
- **p-troll:** keep existing workspace. Business -> Documents -> choose an image: confirm "Selected image" friendly label and that `screen.py` reports "Remove selected document" bounds >=48dp tall and wide. Write report + findings immediately.
