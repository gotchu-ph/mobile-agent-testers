# Gotchu Customer — agent brief

Read `AGENT_BRIEF.md` first for the rules, tools, action budget, and the required
`results/<persona>/report.md` + `findings.json` format. This file adds the Gotchu mission.

You are testing the **Gotchu** customer Android app in the shared test environment.
The app is English-only and for Philippine users (`en-PH`). Ignore translation issues and
other languages.

## Account and environment

- Read your persona in `personas.json` (use your `PERSONA` id).
- Use ONLY your persona's `test_phone` and `test_email`. Never use a real number or email.
- If asked for OTP, use `123456` (test-environment fixed code). No SMS is sent.
- The test build may show dev/test shortcuts; they are expected. Do not use production.
- Payments are in sandbox/test mode. Never enter real card or bank details. Use sandbox controls
  and note the payment result. Never expect a real charge.
- Locations should use your persona's city/coordinates and a Philippine address. Use a test
  address when free text is required.

## Mission

Explore as a real new customer and look for user-visible bugs, confusing steps, broken layouts,
silent failures, and validation gaps.

Prioritize:

1. Onboarding/login: phone entry, OTP, permissions, profile, address, legal acceptance, KYC
   status/flow.
2. Discovery and booking: home/search, provider profile, service details, options, address,
   schedule/availability, vouchers, checkout/payment (sandbox), success/failure states.
3. Bookings: my bookings/activity, booking detail, tracking, receipt, cancel/reschedule/extra
   charge/dispute paths where visible.
4. Calls + push (in scope, do not skip):
   - TRTC calls: start a call from chat/booking when the call action exists; check microphone/camera
     permission prompts, call screen, mute/camera/speaker controls, end call, and failed/no-answer
     handling. In a paired run, answer from the partner device and verify audio/answer state; note
     whether the other side was live if nobody answered.
   - FCM push: check notification permission, background the app, trigger a status/chat/booking
     push where possible, then tap the notification and verify routing. Check the in-app
     notifications screen and notification preferences too. Distinguish "no push arrived" from
     "push arrived but opened the wrong screen".
5. Wallet, support/help, tickets, blocked accounts, settings: accessibility, notification
   preferences, saved addresses, payment methods, language screen (English only), delete account.
6. Edge cases: invalid/partial inputs, double tap, back navigation, stale/empty/error states,
   denied permissions, background/foreground, large text, dark mode, long text.

When a step is blocked, note the exact screen and what you tried. Do not loop; finish the report.
Report any test-environment failure (OTP rejected, API/auth 401, blank app, crash) prominently
as `Test setup` and distinguish it from a product finding.
