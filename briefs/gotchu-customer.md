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
- Test data facts: the only seeded bookable provider is in **City of Tacloban, Leyte**.
  Categories with no provider in your persona's city show "Not in your area" — that is
  expected. For any booking/payment/cancellation test, add a Tacloban service address and
  continue from there; still report empty/no-provider states in your persona's real city.
- Test accounts persist between runs. If your account already has stale addresses, active
  bookings or old profile data from an earlier run, use Settings → delete account and
  register again with the same test phone before testing (record that path too).
- Review test-phone accounts are auto-KYC-approved by the test backend. A fresh registration
  after delete therefore skips the KYC prompt by design; do not report the missing KYC prompt
  as a product defect. KYC screens/status can still be inspected from Profile/verification
  entry points if reachable.
- The emulator clock may run in UTC while booking/activity timestamps are formatted in
  Asia/Manila (UTC+8). Compare with that timezone and do not report the +8h difference as a
  bug. The status bar is 12-hour: "4:13" means 16:13 UTC, so 16:13Z + 8h = 12:13 AM next day
  in Manila; an Activity time like 12:13 AM is correct for a 4:13 PM status-bar clock.
- Service Notes accepts long text on the backend with no 100-character limit; if typing
  appears to stop early, re-check with slower input/paste before reporting truncation.
- Search typed results are coverage-scoped to the first saved addresses: far-away providers
  should not appear under Matched Services/Providers. No-query Popular Services/Top Providers
  may still backfill providers from other areas by design; do not report that as an error.
  If a far-away provider appears in typed results, record the account's saved addresses and
  distance.
- All personas share the seeded QA provider (Gab Tubero) and run concurrently. Existing
  bookings plus the provider's 30-minute buffer can make nearby times unavailable even inside
  the published store hours (e.g. a 10:00 AM booking blocks 9:00 AM). Pick an offered slot or
  "Earliest available" instead of reporting a store-hours contradiction. If a slot offered in
  the picker is rejected after Next because another concurrent booking landed in the buffer
  window, pick a newly offered slot; the stale slot should clear and availability refetch.
- If a Summary total/grand total is below the fold or clipped at first view, swipe to scroll
  to the end first; only report clipping if end-of-scroll still leaves it under the footer.
- Chat unlocks after the provider accepts any booking (Booking Details shows a hint while
  Awaiting Provider). Consultation call gating is consultation-only: audio opens from 10
  minutes before the slot during PREPARATION, video during IN_PROGRESS; chat opens after
  acceptance for all types and accepted home-service bookings may show voice call in chat.
  Do not report missing chat/call actions on Awaiting Provider bookings as defects.
- On the booking Scan-to-Pay QR, the DEV TOOLS sandbox pill works (other personas completed
  failure/success on the same build). If a tap seems to do nothing, re-read the latest
  screenshot and retry the box centre; do not report as a product bug.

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
7. Cancellation and penalties (behavior personas): if your persona is hesitant, undecisive or
   cancellation-prone, follow the persona goal phases. Record prices/fees shown before and
   after, whether the app warns about a penalty before confirming, refund amount and timing,
   and wallet/escrow state after cancellation. Never loop: one cancellation per timing window
   is enough (early vs close to appointment).

## Behavior phases (hesitant / undecisive / canceller)

Play the persona, don't just describe it:

- **Hesitant:** open at least two providers, read services and prices fully, go to checkout and
  stop before paying once. Note what made you hesitate (unclear price, hidden fees, missing info).
- **Undecisive:** switch provider/service/address/schedule at least once mid-flow, then finish
  and pay (sandbox). Note any lost state when you went back.
- **Canceller:** cancel a paid booking via the app. Record the exact penalty/refund wording and
  amounts, then check wallet/bookings/chat for what actually settled. If budget allows a second
  booking, cancel it close to the scheduled time and compare the penalty.

When a step is blocked, note the exact screen and what you tried. Do not loop; finish the report.
Hard budget rule: reserve the final actions for the report. After at most ~90 tool calls (or
when the flow is mostly tested), stop exploring and write `results/<persona>/report.md` +
`findings.json` immediately. Never let the turn limit end the run without a report - an
unfinished report is worse than fewer screens covered. Do not re-verify the same screen more
than twice.
Report any test-environment failure (OTP rejected, API/auth 401, blank app, crash) prominently
as `Test setup` and distinguish it from a product finding.

## Regression checks for this build

- On the OTP screen type all 6 digits quickly in one go (and try paste/autofill); no digit may be dropped.
- If you try Settings -> Delete account: the confirmation field/error must be visible, and delete must succeed or show a specific reason (not generic "Please try again").
- On Booking Details / Summary / Provider Profile, scroll to the very end at your font scale and confirm the last content can sit clear above the sticky Next/Estimated Total footer. Only report overlap if it still cannot be scrolled clear.
- The voucher total / grand total on Summary must be fully readable above the footer.
- After paying, open Activity: the booking card should show the current status (e.g. Awaiting Provider), not "Payment Pending".
- Provider card distance should be local to the Tacloban service address (not hundreds of km).
- Onboarding "Browse as guest" must show the full label.
