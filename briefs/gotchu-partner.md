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
  supported by the backend and record it.
- KYC/documents: the emulator gallery is seeded with fake test documents. Run
  `python3 scripts/android/seed_gallery.py` once before the first upload (rerun if the photo
  picker shows nothing). Upload those `test-*` images for every document slot. Never upload
  real IDs or real personal documents. The emulator gallery is empty by default — if the
  picker shows "No photos or videos", rerun the seed script instead of recording a blocker.
- A document slot that only offers the camera (e.g. Personal Valid ID, "gallery uploads not
  permitted"): use the in-app camera and take whatever the emulator's virtual scene shows.
  That capture is a valid synthetic file for the test environment; do not treat the camera
  requirement itself as a blocker.
- Uploads are stored and reviewed later (status PENDING, never auto-verified). Passing the
  upload step is expected to let onboarding continue to the next steps; if an admin-approval
  gate blocks a later step, record the exact screen and whether service creation was
  reachable.
- Payments/payouts are sandbox/test mode. Never enter real bank details or expect real money.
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
Report any test-environment failure (OTP rejected, API/auth 401, blank app, crash, KYC blocker)
prominently as `Test setup` and distinguish it from a product finding.
