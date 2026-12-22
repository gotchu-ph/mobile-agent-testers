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
