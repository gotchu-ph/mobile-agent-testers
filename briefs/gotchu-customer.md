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
- Search typed results are coverage-scoped to your saved addresses: providers outside every
  saved address should not appear under Matched Services/Providers. No-query Popular Services/Top
  Providers may still backfill providers from other areas by design; do not report that as an error.
  If a provider outside all saved addresses appears in typed results, record the account's saved
  addresses and distance.
- All personas share the seeded QA provider (Gab Tubero) and run concurrently. Existing
  bookings plus the provider's 30-minute buffer can make nearby times unavailable even inside
  the published store hours (e.g. a 10:00 AM booking blocks 9:00 AM). Pick an offered slot or
  "Earliest available" instead of reporting a store-hours contradiction. If a slot offered in
  the picker is rejected after Next because another concurrent booking landed in the buffer
  window, pick a newly offered slot; the stale slot should clear and availability refetch.
- If a Summary total/grand total is below the fold or clipped at first view, swipe to scroll
  to the end first; only report clipping if end-of-scroll still leaves it under the footer.
  The same rule applies to long scroll screens: Home's Recent bookings helper / Active Booking
  card at the end of the list, and the New address House/Lot and Zip fields below the fold —
  swipe to the end and report only if they still cannot clear the footer.
- Onboarding "Your location" may be prefilled from the emulator's GPS coordinates by design;
  do not report the prefetched address as a defect when it matches your persona's city/coordinates.
- Search typed results are coverage-scoped to all of your saved addresses (not only the one
  selected in the Home header). A provider that serves any saved address (e.g. your Tacloban
  address) is in scope even when another address is selected; do not report it as a far-away
  leak. Record saved addresses and distance if it still looks wrong.
- The fixed footer (Next/Back) on booking screens stays behind the open keyboard by design; dismiss the keyboard before tapping footer actions. It is not a defect when the footer is hidden while typing.
- Bottom-sheet address lists and scroll screens may need a swipe to reveal additional saved addresses; scroll before reporting an address missing from the sheet.
- If a screenshot and the uiautomator tree disagree after navigation, trust the current screenshot for tap coordinates (the tree can lag one screen); retry a button at its visible centre before reporting it dead.
- Sign in keyboard: Continue is intentionally scrolled above the numeric IME at 130%, which can scroll the field label under the header; that is accepted as long as the field, inline error and Continue are visible/tappable.
- Free-text/address dropdown search: if typed filter text does not appear in a picker search field, retry once, clear it, or pick the option from the scrolled list; never loop the same tap. Stop by about 80 screenshots and write `report.md` + `findings.json` with the rows you covered.
- If Delete account is blocked by a stale test-account withdrawal in progress from an earlier run, keep the existing account and cover the remaining rows; C03/C04/C15/C16 are also covered by other personas. Do not spend the run retrying delete.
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

## Pass 12 checks (security + polish)

- Dark theme is explicitly deferred by the owner; do not file dark mode this pass.
- Security & Password (Settings): open Settings -> Security & Password. Set up a non-weak 6-digit PIN - use `284913` (the OTP stays `123456`; `123456`, `000000`, repeated/sequential/pattern PINs such as `123456`/`121212`/`112233` are rejected with "Choose a less predictable 6-digit PIN."). Then enable biometrics if the emulator supports it and enable App-launch lock. Test: wrong PIN 3 times shows a lockout countdown (30s) that persists after an app restart; correct PIN after the cooldown clears attempts; Forgot PIN clears PIN/biometrics/app lock/lockout and signs out to OTP.
- With a PIN or biometrics configured, opening Wallet, Cash In, Payment History, payment confirmation, payment success/receipt, Profile wallet balance, or confirming Delete account prompts for unlock/PIN. Payment confirmation and delete account must always prompt fresh (not reuse a recent unlock). Cancelling leaves no booking/charge/deletion. Profile wallet balance shows a masked `••••••` amount until unlocked. Turning off App-launch lock or biometrics requires auth. Turning off/backgrounding the app over 5 minutes relocks; no Face ID/PIN prompt should appear just from `inactive -> active` transitions.
- App lock privacy: while the lock screen is up, notification cards, call overlays, deep links, and wallet/earnings data must not show above the lock.
- Account switch/logout: the next account must not inherit the prior account's PIN/flags; registering again after delete starts with security cleared.
- Delete account: lowercase `delete` or mixed case must be rejected with an inline "Type DELETE in capitals to confirm." message; exact `DELETE` is required. Blocked account shows disabled Delete with the specific blocker hint and View bookings / Contact support actions.
- App permissions: each row explains its purpose and current status; denied/askable rows offer Allow access + Open settings; blocked rows open Settings; granted rows are informational (not tappable-looking); Settings steps text is visible.
- Legal modal footer on an unread doc says "Scroll to end" and scrolls; once read it shows Next / Accept and continue.
- Confirm booking/summary: Price Breakdown always shows Subtotal and Total (voucher row only when discounted); payment confirm shows the selected service name (e.g. Gripo Fixing), not just category "Plumbing".
- QR Ph refund disclosure appears on the payment step and payment confirm screen with Learn more; refund/ledger wording says Refund / Refunded to your Gotchu wallet. Cancelled booking success and receipt show Booking cancelled and refund details (no Paid in full). NCR review shows one Region row. When & where Next shows "Choose a date and time to continue." / "Choose a time to continue." when no slot is selected; date/time chips wrap without clipping; Home recent-bookings empty state clears the bottom nav; first fields/notes are visible above footers/keyboard at 130%.
- Provider profile: clean fixture data, no empty review body, readable cover text and initials fallback if avatar is blank. If the shared QA fixture still shows `Plumber Plumber Plumber` or an empty review, report as Test setup/fixture, not product code (UI now hides empty review text and keeps initials/cover scrim).

## Pass 13 checks (rerun fixes + true 48dp targets)

- QA provider fixture was restored (clean cover/avatar, single-line tagline/description); verify the Tacloban provider is discoverable again and booking/payment flows can be reached. If not, report as `Test setup` with exact screen/API state.
- Mobile sign-in: tapping Continue with the number empty must show an inline "Mobile number is required" message (not silence). Short numbers still show the valid-number error.
- Provider profile unavailable state must never show a raw provider UUID or `Provider not found: <id>`; it should read "This provider is no longer available." with Retry/back actions, and no Select/Book footer.
- Rebook on a stale/unavailable provider must show an honest "This provider or service is no longer available." dialog with Cancel/Browse services, not claim options are shown. With the seeded provider fixed, Rebook on a completed/cancelled Tacloban booking should open the flow.
- 130% font: Home recent-bookings empty helper must clear the bottom nav; registration first fields/last fields must scroll clear of footers/keyboard at 100/115/130%; Delete account's primary button/hint must stay above the keyboard (tap hits the button, not a keyboard suggestion); Verify code title must not clip; popular-service cards and All Services category labels must wrap cleanly.
- Touch targets (app-owned controls >=48dp + named): Continue/Back, header back/help/copy, Browse as guest, Terms/Privacy links, legal modal Close/tabs/footer, Current/History tabs, booking filters, booking footer receipt/Rebook/More, Delete account/success Done and blocker links, View all services, voucher Remove/See all. Filled buttons may be 48px tall; compact chips/icon controls should keep their visual size inside a transparent target (report if a control looks puffy or overlaps).
- Dark theme remains deferred; do not file dark-mode issues.

## Pass 14 frozen verification matrix (mandatory, final pass)

Pass 14 is closed. The frozen matrix below applies to Pass 14 closure personas (c-pia, c-jojo, c-hesitant) only. Pass 15 new personas (c-troll, c-hacker, c-ron, c-rosa) are exempt from re-running every C01-C16 row: cover only rows their Pass 15 mission directly touches, and focus budget on the Pass 15 instructions below. When a Pass 14 persona does run, report **every** row below in `report.md` under a "Pass 14 matrix" section. Each row must state PASS/FAIL, list the screenshot ID(s), and for controls include the `screen.py` measured width x height bounds in dp. A missing row fails the rerun. If a row fails, report the real product defect; do not skip rows to save budget. Dark mode and native Android date-picker controls are the only excluded findings: the Material date-picker dialog (day cells, month/year and selected-date header, Cancel/Confirm buttons) is platform-native; only in-app controls are in scope. Touch-target pass bar is measured >=48dp (controls are built with 52px targets where needed; do not report 50px+ controls as undersized). Pass 14 supersedes conflicting older notes above (e.g. "Download QR" is now "Share QR", and "More options" is not expected anywhere).

| ID | Screen | Check |
|----|--------|-------|
| C01 | Sign in | Empty and short number show inline messages; Continue visible and tappable above numeric keyboard at 130% on small phone; phone field + Continue >=48dp. |
| C02 | Verify code | 6-digit single-shot accepted; title not clipped at 130%; Back/Continue >=48dp. |
| C03 | Onboarding - Your location | Zip field reachable/clear of sticky footer on first view; Back/Continue >=48dp. |
| C04 | Onboarding - How did you find us | Continue with none selected shows inline/banner validation (not silent); option rows >=48dp; referral paste >=48dp. |
| C05 | Onboarding/Browse guest/legal | Browse as guest label visible + 48dp; Terms/Privacy links 48dp; legal modal Close/tabs/footer 48dp; scroll-to-end state works. |
| C06 | Home | Recent-bookings empty helper clears bottom nav at 130%; search field/clear/guide >=48dp; popular service cards + All Services labels wrap cleanly; How booking works >=48dp. |
| C07 | Provider profile | Featured service card tap shows visible selected state + checked semantics and helper copy matches; Select Provider footer 48dp; description has View more/less with descriptive labels; no UUID/raw error; unreachable provider shows friendly message + Retry/Back, no select/book footer. |
| C08 | When & where | Date/time picker button visible/tappable above footer on first view at 130%; mode buttons, clear selection, reminder chips >=48dp; calendar day cells 48dp (app-owned); Next/Back 48dp. |
| C09 | Booking Details | Service Address wraps/full readable; Edit links >=48dp; notes/fields keyboard clear; Rebook stale provider honest dialog; footer receipt/Rebook/More >=48dp. |
| C10 | Summary | Invalid voucher error visible adjacent to input (no hunting/scroll); valid voucher applies; resume draft returns to saved step; changing schedule preserves voucher or shows explicit removal notice; payment method shows service + provider name; totals clear of footer. |
| C11 | Payment / QR | QR Share (formerly Download QR) label clearly says Share and opens share sheet; refund disclosure readable; controls >=48dp. |
| C12 | Cancel booking | Selecting reason does not prefill free-text note; sheet actions >=48dp. |
| C13 | Activity / Bookings | Tabs All/Bookings, Mark all read, Open activity guide, filters, service reminder chips, View receipt/show all >=48dp; awaiting provider status correct. |
| C14 | Wallet | Add funds to wallet >=48dp; wallet controls clear. |
| C15 | Registration/address | First/last fields + Save/Back footer clear of keyboard; New address save above IME; zip field visible; fields/chips/dropdowns >=48dp. |
| C16 | Settings/Delete account | Delete account primary/hint above keyboard; success Done/blocker links >=48dp. |

Fixture/input note: use the seeded Tacloban QA provider for booking/payment/cancellation paths, sandbox payments only, and the persona's saved addresses/geo as before. Customer build must record the installed commit SHA in the report.

Pass 14 final short verification instructions:
- **c-pia:** keep the existing signed-in account. Short verification only: verify Cash In preset amount chips are now >=48dp tall (reported widths/heights), verify Delete account confirmation field and inline "Type DELETE in capitals to confirm." error stay fully visible above the sticky footer while the keyboard is open (type lowercase `delete`), and verify the foreground Booking Cancelled notification card no longer covers the screen header/back control. Write `report.md` + `findings.json` immediately after these checks; mark other matrix rows PASS with prior-pass status retained and note which rows were re-verified this run.
- **c-jojo:** keep the existing signed-in account at 130% on the small phone. Short verification only: verify the Activity header "Open activity guide" button is fully on-screen and >=48dp wide, verify Cash In preset chips are >=48dp tall, verify the Cancelled booking provider location meta wraps in full (no "Ley..." ellipsis), and verify the Booking Cancelled notification card no longer covers the header. Write the report immediately after these checks; retain prior-pass rows as PASS.
- **c-hesitant:** keep the existing signed-in account at 115%. Short verification only: after OTP sign-in, open Profile and confirm the wallet balance resolves/masks correctly (not stuck hidden), tap View wallet and confirm Wallet opens promptly (no "Checking security." spinner/hang); confirm the booking-flow overflow label "Leave booking" opens "Leave Booking?" and the refund info modal Close target remains >=48dp. Write `report.md` + `findings.json` immediately after these checks; retain prior-pass rows as PASS.

## Pass 15 next-wave instructions (new personas only)

These instructions supersede the Pass 14 matrix for c-troll, c-hacker, c-ron and c-rosa. Do not spend budget re-checking all C01-C16 rows; cover only what the mission touches. Still use `screen.py` evidence for any layout/touch finding, and record the **actual device model, screen resolution, density, font scale and theme** in the report (so a profile fallback is visible). Report blockers/major/minor findings; triage cosmetic findings with screenshot IDs. Intentional sandbox/test tooling (DEV TOOLS sandbox pill, Withdraw developer tools) is not a defect unless exposed outside test scope or unsafe by default. Dark mode, native Android date-picker controls and fixture residue are excluded. Always finish `report.md` + `findings.json` before the action budget ends.

- **c-troll (spam + Rush booking/cancel):** Use only your own test phone `+639171234578`, and you may use up to ~150 tool calls so the spam caps and Rush cycles both finish (always reserve final calls for the report). **Test-account OTP exemption:** the test backend intentionally exempts reserved test phones from OTP wrong-code lockout and gives them 24h OTP expiry, so repeated wrong codes returning the same invalid-code message (and no attempt lockout) is expected Test setup, NOT a product defect; resend cooldown is still enforced (client lockout after 3 resends). Spam caps: about 5 OTP resends, 6 wrong OTP attempts, 10 voucher applies, 3 Rush book/cancel cycles, and 5 repeated submits on any action (double-tap/back/rapid refresh). Stop spamming at the first lockout/rate-limit, record the exact message and whether the screen stays usable. Then find **Carlo's Rush Home Fix** via Rush/discovery (provider p-carlo's hours were extended before your run). As soon as the booking appears in Activity/Bookings (expected **Awaiting Provider/Unassigned**, since p-carlo's emulator is offline), open the booking details and **cancel it manually via the app** — do not just wait for the 5-minute scan timeout. Record booking state, payment/refund wording (e.g. "No payment was charged" vs returned to Gotchu wallet), receipt, and wallet balance. If the dashed **DEV TOOLS** pill is visible on Scan to Pay, tap its screenshot centre at real pixel coordinates once and wait 2 seconds: if the "Payment simulation" sheet opens, choose **Simulate paid** and verify the paid booking receipt/cancel; if two taps do nothing, record it once as Test setup (not a product defect) and cancel the unpaid booking anyway. Repeat a second Rush book/cancel cycle only if the first cancels cleanly; stop at 3 cycles or first rate-limit. Do not use another persona's phone or account.
- **c-hacker (black-box customer):** Use only `+639171234580`, and you may use up to ~140 tool calls to cover the security checks and still finish the report. Stay strictly black-box on the device/UI/ADB: no API calls, DB/cloud access, or other accounts. Try app-lock/PIN bypass (if setting a PIN, use `284913`), back/deep-link leaks, malformed or very long inputs, repeated auth/OTP attempts, dev-tools exposure, stale session/relaunch, and clipboard/notification privacy. Stop at a lockout or destructive dead-end, report exact steps, screenshots and impact, and distinguish intentional test tooling from a real bypass.
- **c-ron (plain-English customer):** Use `+639171234582`. Complete one end-to-end booking with sandbox payment as a non-technical middle-aged user. Read every message and report unclear jargon, errors that do not say how to fix the problem, hidden next steps, or labels you had to guess. Keep one concise findings list; no need to cover unrelated matrix rows.
- **c-rosa (fresh customer, small phone 130%):** Use `+639171234584`. Register as a fresh customer if needed (test-phone auto-KYC is expected) on the small phone at 130% font. Complete one booking with sandbox payment using p-carlo if shown/offered, otherwise the seeded Tacloban provider. Report cut or overlapping text, hidden controls, keyboard/footer issues, unclear labels, and any step that made you hesitate. Verify the actual device is the small-phone profile (Nexus 5, Android 11) in your report.

**Focused c-troll rerun on customer `846e8e53c` (duplicate Rush booking fix):** keep existing account. Short verification: start Rush for Carlo's Rush Home Fix → reach Finding Provider → confirm one active booking in Bookings/Current (note its reference) → press Android Home, reopen the app from launcher → confirm it returns to the same Finding Provider request and Bookings/History/Current show ONLY that ONE active FINDING booking (no second GTC record). Tap header Back → Cancel request; confirm it cancels that booking, Home shows no Active Booking card, and no other FINDING booking remains. If time allows, repeat background/foreground once more. Write `report.md` + `findings.json` immediately after; stop at first duplicate or clean pass. Do not wait for the full 5-minute timeout unless needed.

**Focused c-troll rerun on customer `1cd59c5f9`:** keep the existing account/address (Draft residue may appear; ignore old records). Short verification, in order:
1. Start Rush for Carlo's Rush Home Fix, reach Finding Provider, tap the header Back arrow: expect a "Cancel Rush request?" confirmation (Stay keeps searching; Cancel request cancels and leaves). Confirm pressing Back no longer silently cancels.
2. If time, let a Rush request reach its ~5-minute scan timeout; after "No providers nearby", leave and check Home no longer shows an active Finding provider card for that expired request.
3. Start another Rush request if needed and manually cancel it via Booking Details; confirm the detail shows Payment "No payment was charged" and Receipt shows "Booking cancelled" with "No payment was charged" (no "-" payment ref, no false wallet refund).
4. Optional if Scan-to-Pay is reachable: tap DEV TOOLS once, wait 2 seconds; if Payment simulation opens, Simulate paid and check the paid cancel/refund path; if two taps do nothing, note Test setup and stop.
5. Remaining spam caps if budget allows: voucher applies up to 10, resend taps up to 5, repeated submits up to 5. Write `report.md` + `findings.json` immediately after checks.

**Focused reruns on customer `48d519c12`:**
- **c-ron:** keep your existing signed-in account. Short verification only: check the plain-English copy changes — Rush mode description now explains a provider is assigned and sent as soon as possible (no "faster dispatch" jargon), Booking summary says "Price includes all fees", Provider profile coverage reads "Serves 1 city", Activity booking card provider/service names wrap to 2 lines, and receipt Provider row wraps in full. Verify Onboarding "Browse as guest" button is >=48dp tall (`screen.py` bounds) if reachable, or retain prior noted target issue as fixed in source only if not reachable. Confirm the active booking header shows visible "Leave" text beside the 3-dot icon; tapping it opens Leave Booking/Cancel Rush. Write `report.md` + `findings.json` immediately after; no new booking required.
- **c-hacker:** keep your existing account and App-launch lock/PIN `284913` enabled. Short verification only: (1) force-stop/relaunch to lock screen and confirm subtitle no longer promises "or use biometrics" when biometrics are unavailable; hardware Back still stays locked. (2) Settings -> Security & Password: app-launch lock row must be one named accessible switch (`screen.py` bounds >=48dp tall/wide) and toggling whole row works; cancelled auth leaves it on. (3) If budget allows, cover the previously uncovered checks: payment confirmation and delete-account require fresh PIN even right after unlock, and clipboard/notification privacy on lock screen. Write `report.md` + `findings.json` immediately after; do not delete the account.

**Focused c-troll rerun on customer `42e6f4c3b` (fresh build):** keep your existing account and prior cancelled paid booking (e.g. GTC-2026-000064). Short verification only: (1) open the prior paid cancelled booking via Activity -> View receipt: hero says "Booking cancelled" with "Payment/refund details below" AND the receipt body now includes a Refund row showing the amount returned to your Gotchu wallet (no missing refund line). (2) Start a new Rush request for Carlo's Rush Home Fix and let it hit the ~5-minute timeout; confirm the card behind/after the timeout dialog no longer says "Finding a provider nearby" / "Searching within..." with active progress — it should show the ended/no-provider state, and Home/Current still show no active booking. (3) On the sign-in Verify code screen, request a resend after the countdown: confirm the boxes clear and only the green "OTP resent" banner shows (no red boxes or "Please enter the 6-digit verification code." error until you submit an incomplete/wrong code); correct code 123456 still signs in. Write `report.md` + `findings.json` immediately after; no booking/payment needed.

**Focused reruns on customer `88352f40d` (fresh build):**
- **c-troll:** keep existing account/bookings. Short verification: open existing auto-cancelled Rush booking GTC-2026-000066 detail -> Cancelled by should read "Auto-cancelled (no provider accepted)" (not "You"), reason unchanged, Payment method row should be hidden for this unpaid cancelled booking. Open its receipt: no Payment method "QR Ph" row; press header Back -> returns to Booking Details (not Home); reopen receipt and press Android Back -> returns to Booking Details. Also open prior paid cancelled GTC-2026-000064 receipt -> Refund row still shows amount returned to Gotchu wallet and header Back returns to its Booking Details. No new booking/Rush timeout needed unless verifying none of these exist.
- **c-hacker:** keep existing account/PIN `284913`, App-launch lock enabled. Short verification: open Settings -> Security; confirm App-launch lock card is ONE named checkable switch node in `screen.py` (no parent clickable "App-launch lock" + child switch duplicate), and tapping the card title/header area toggles it (PIN prompt when turning off; Cancel leaves ON). Confirm Biometrics row and App PIN action row each expose one actionable node (no duplicate parent SectionCard node). With App-launch lock ON, press Recents -> task card black/redacted. Toggle App-launch lock OFF with PIN -> without relaunch/force-stop, press Recents/screenshot -> content visible again immediately (FLAG_SECURE cleared). Toggle ON again -> Recents redacted immediately. Confirm lock screen subtitle still drops biometrics wording. Write immediately after.
- **c-ron:** fresh run will start at onboarding; verify "Browse as guest" is fully visible on screen and `screen.py` reports its button bounds >=48dp tall (not clipped at bottom). Then sign in with existing account; Activity booking GTC-2026-000062 card shows service name "Gripo Fixing" under provider Gab Tubero (both readable). Open Gripo Fixing booking mode sheet -> subtitle reads plain "Choose Scheduled to pick a date and time, or Rush to get a provider assigned now." No booking or payment needed; write immediately after.

**Focused c-hacker rerun on customer `f091afdae` (fresh build):** keep existing account/PIN `284913`, App-launch lock enabled. Short verification: (1) Settings -> Security App-launch lock card: tapping the switch, row title/description, and card heading must all toggle (PIN prompt when turning off; Cancel keeps ON). `screen.py` tree must show ONE named checkable switch node for the card and NO duplicate clickable inner node; Biometrics row and App PIN rows also only one actionable node. (2) With lock ON, Recents card is black/redacted. Toggle lock OFF with PIN: WITHOUT relaunch, Recents/screenshot shows content immediately; toggle ON -> redacted immediately. (3) Force-stop/relaunch lock screen has NO "Sign out" button (only Forgot PIN), Back stays locked, subtitle drops biometrics promise. Write `report.md` + `findings.json` immediately after.

**Focused c-ron smoke on customer `52c6ec6fd` (fresh build):** keep existing signed-in account. Short plain-English verification only, write `report.md` + `findings.json` immediately after: (1) Open Wallet and Cash In/Add money screen (and payment step if reachable): confirm wording is plain "Add money", "Money added", "Added via", "Balance changes" (no remaining "Cash in", "Cash In", "Deposit", "Adjustment" labels/buttons/filter labels/helpers). (2) Profile: row reads "Identity verification" (no "Identity (KYC)" or "KYC" jargon). (3) Bookings/Activity: an awaiting booking shows "Awaiting provider" (not "Awaiting"), and any booking with no assigned provider shows "Provider to be assigned" (never "Unassigned"); existing booking GTC-2026-000062 still shows service "Gripo Fixing". (4) Flag any new unclear jargon, broken sentence, or cut label introduced by these copy changes. No new booking/payment needed.

## Pass 16 instructions (rewards, referrals, permissions)

These supersede the Pass 14/15 matrix for c-tess and c-ron only. Record actual device, resolution, density, font scale, theme, and every screenshot ID. Complete `report.md` + `findings.json` before budget ends. No API/DB/cloud access from the agent; use ADB/UI only.

- **c-tess (fresh customer, `+639171234586`, Pixel 6 Android 13 115%, light):** Register fresh with test OTP `123456` (auto-KYC expected). On "How did you find us?" choose a source and enter referral code **FQ4B2J**; confirm Review shows it, finish registration, then open Profile -> Referrals and confirm "Referral linked" (code input hidden), plain wording, no promise that c-tess earns a reward, no UUID/raw enum. Then run the customer permission matrix with up to ~130 calls (always reserve report calls): revoke camera, fine/coarse location, and `POST_NOTIFICATIONS` via `adb shell pm revoke com.gotchu.mobile.v1 <permission>`; deny once -> capture PermissionFallback copy/buttons and verify manual alternate paths still work (address search/map, library/PDF, Not now). Simulate blocked with `adb shell pm set-permission-flags com.gotchu.mobile.v1 <permission> user-fixed` -> only Open settings; open Settings -> enable -> return and confirm status updates without relaunch. Before each restore run `pm clear-permission-flags ... user-fixed user-set` then `pm grant`; confirm with `dumpsys package`. Check Profile -> App permissions rows/status/instructions. Best-effort microphone/call denial if call entry is reachable; otherwise note not reachable. Do not book/pay unless needed for a permission path; leave all permissions granted.
- **c-ron (existing customer, `+639171234582`, Pixel 5 Android 12 115%, light):** Referrer UI + errors (up to ~100 calls). Open Profile -> Referrals: confirm card says you earn ₱50 when an invited customer completes a ₱500 booking, progress shows Invited 1 and Rewarded 1 (record actual values), Rewards shows "Voucher issued" (not raw `ISSUED`) and ₱50. Tap Share code -> share sheet message is honest (no "We both win") and contains code `FQ4B2J`. In "Have a referral code?" enter: own code `FQ4B2J` -> expect "You cannot use your own referral code"; invalid code `NOTAREALCODE` -> expect clear invalid-code alert, field usable; another valid test code `MZWGSE` -> expect "Referral codes must be entered before your first service" because this account has prior service history; confirm no link/reward changes. Open My Vouchers and find the Referral Reward ₱50 voucher (readable title/amount/expiry, no cut/overlap); optionally open Apply/detail only. Report unclear words/raw IDs/UI issues; do not delete account.

**Focused c-tess rerun on customer `8f399f560`:** keep the existing c-tess account (`+639171234586`); sign in with OTP `123456` if the run starts at login, and confirm Profile -> Referrals still says "Referral linked". Short verification only: revoke fine+coarse location; Profile -> Addresses -> Add address -> deny domain prompt once and confirm the spinner/"Getting your location…" does not stay stuck; tap "Pick on map" and confirm it opens the map picker; deny location there, search "Tacloban", select a result and pick it on the map; confirm no raw `ExpoLocation.reverseGeocodeAsync` text anywhere and the New address cascade (region/province/city/barangay) fills from the public lookup. Confirm a plain actionable error appears only if lookup genuinely fails. Deny `POST_NOTIFICATIONS` once and check Notifications -> Delivery health now says "Not allowed" (not "Blocked in phone settings") while Allow access is still offered. Open Profile -> Change profile photo and check Take photo / Choose from library bounds are >=48dp tall. Restore all permissions granted and clear user-fixed/user-set flags; write `report.md` + `findings.json` immediately. Known accepted limitation: setting `user-fixed` via ADB without an app prompt still shows Allow access until tapped (Expo cached blocked flag); do not re-report unless it dead-ends after the tap.

**Focused customer reruns on `a2ceb2d34` (rewards/referrals/permissions):**
- **c-tess:** keep the existing c-tess account (`+639171234586`); sign in with OTP `123456` and confirm Referrals still says "Referral linked". Revoke fine+coarse location; Profile -> Addresses -> Add address -> deny the prompt once; confirm the spinner/"Getting your location…" does not stay stuck and the map card shows "Tap to set your location on the map." Tap "Pick on map" and confirm it opens the map picker. Deny location there, search "Tacloban", select a result and pick it on the map; confirm NO raw `ExpoLocation.reverseGeocodeAsync` text anywhere and the New address cascade (region/province/city/barangay) fills from the public lookup, or a plain actionable message appears if lookup fails. Deny `POST_NOTIFICATIONS` once and confirm Notifications -> Delivery health says "Not allowed" while Allow access is still offered. Open Profile -> Change profile photo and confirm Take photo / Choose from library bounds are >=48dp tall. Restore all permissions granted and clear user-fixed/user-set flags; write report + findings immediately. Known accepted limitation: direct-ADB `user-fixed` without an app prompt shows Allow access until tapped.
- **c-ron:** keep existing account (`+639171234582`). Open Profile -> Referrals and confirm the page scrolls so the Rewards card is fully visible ("Voucher issued", ₱50 readable). Open My Vouchers: confirm the Referral Reward expiry line shows the full date ("Valid until Mar 24, 2027") without truncation, and the voucher code chip target is >=48dp tall via `screen.py`. Do not create a new booking; optionally confirm a failure screen's Try again is fully above the nav bar only if reachable. Write report + findings immediately.

**Focused c-tess rerun on `e22246eed`:** keep existing account (`+639171234586`); sign in with OTP `123456`. Short verification: Profile -> Notifications -> Delivery health "Re-register this device" button bounds must be >=48dp tall via `screen.py`. Confirm Referrals still linked and no UI errors. Backend registration-with-referral error was fixed and covered by backend tests; do not create another account. Write report + findings immediately.

## Pass 17 instructions (fresh customer personas, online consultation + chat/report/block/video call)

Pass 17 uses fresh test customers only (`c-kiko` +639171234587, `c-lani` +639171234588). These instructions supersede earlier matrices for these two personas. All test-phone accounts are auto-approved by the test KYC/OTP flow; OTP is `123456`. Pair A is `c-kiko` with partner `Migs Agent Consultation`; Pair B is `c-lani` with partner `Tomas Agent Consultation`. Captured evidence goes in `results/<persona>/report.md` + `findings.json`; use `screen.py` bounds for controls. Do not enter phone numbers, emails, URLs, card-like numbers or contact-exchange wording in chat messages; type the exact quoted test strings below. Report blockers/majors/minors; triage Test setup separately. Camera/mic permissions are pre-granted for call stages unless the stage says otherwise.

**Current dispatch: see the newest "Pass 17 dispatch" note at the end of this section.** Only run the stages named for your persona in that note; if a stage is for the other persona/pair, wait for the next dispatch. Always finish `report.md` + `findings.json` before tool budget ends.

### Pass 17 stage scripts (customer side)

- **Stage 2 (both customers, fresh registration + consultation booking):**
  - `c-kiko`: register fresh with your test phone and OTP `123456` (auto-KYC expected, no referral code). Find **Migs Agent Consultation** (Consultation category, online). Read the service details; pick the earliest offered consultation slot within the next 72h (consultation slots are daily 08:00-21:30 Asia/Manila in 30-minute steps; fall back to the next offered day if needed). Confirm no street address is requested for the consultation. Pay with QR Ph sandbox (if the DEV TOOLS pill appears, tap once and choose Simulate paid). Verify receipt and booking status **Awaiting Provider**. Do not open chat or expect messages yet. Write report/findings.
  - `c-lani` (hesitant): register fresh with your test phone and OTP `123456` (auto-KYC expected). Find **Tomas Agent Consultation**. Read the consultation service details, price, duration and online note fully. Start checkout, then **back out once before paying** (e.g. navigate back from the summary/payment step) and record any confusing wording or lost state. Return, re-check the service/slot selection (re-pick the slot if it was lost), pick the earliest offered consultation slot within the next 72h (daily 08:00-21:30 Asia/Manila in 30-minute steps; fall back to next offered day if needed), confirm no street address is requested, pay with QR Ph sandbox (DEV TOOLS -> Simulate paid if shown), and verify receipt and booking status **Awaiting Provider**. Do not open chat or expect messages yet. Write report/findings; note every hesitation/confusion point briefly.
- **Stage 4 (both customers, first chat reply + reports):**
  - `c-kiko`: open Messages/Chat; verify the unread indicator and the partner greeting `Pair A p-migs greeting to c-kiko` from the right provider. Open the thread and confirm unread clears. Try sending empty/whitespace text (must not send). Send exactly `Pair A c-kiko reply to p-migs`; verify it appears once (no duplicate). Long-press the partner greeting -> **Report this message**; verify a reason is required (try submitting without one), choose `Spam or scam`, enter details `Pair A report message test`, submit and verify `Report submitted`. Leave the thread. Write report/findings.
  - `c-lani`: open Messages/Chat; verify the unread indicator and the partner greeting `Pair B p-tomas greeting to c-lani` from Tomas Agent Consultation. Open the thread and confirm unread clears. Try empty/whitespace text (must not send). Send exactly `Pair B c-lani reply to p-tomas`; verify it appears once. Open the thread header options -> **Report conversation**; verify a reason is required, choose `Something else`, enter details `Pair B report conversation test`, submit and verify `Report submitted`. Leave the thread. Write report/findings.
- **Stage 6 (both customers, blocking/blocked-side behavior):**
  - `c-kiko`: verify the partner reply `Pair A p-migs second reply to c-kiko` arrived. Open chat options -> **Block user**; in the confirm dialog tap Cancel first (no block), then repeat and confirm. Verify `User blocked`, blocked banner, disabled composer, history still visible. Use the banner **Unblock** -> verify `User unblocked` and composer enables; send exactly `Pair A c-kiko post-unblock message` and verify sent once. Then open the provider profile from the booking/profile link, scroll to the bottom, tap **Block provider** (Cancel first, then confirm on retry). Verify `Provider blocked` and the blocked card/Unblock control; open Settings -> Blocked accounts and confirm the provider is listed; open chat and confirm the shared blocked state disables the composer/banner. Leave the provider block active. Write report/findings.
  - `c-lani` (blocked by partner): open the thread. Confirm existing history is visible and there is no own-block banner (`isBlocked` is only your own blocks). The composer appears enabled. Send once exactly `Pair B c-lani blocked send attempt`, wait 3-5 seconds and look for an inline amber error near/above the composer (expected `You cannot message this user`). Confirm the draft clears, no new sent bubble appears, and the app does not crash; record the exact banner copy/screenshots. Do not retry in a loop; if there is no visible feedback or a fake sent bubble appears, file a finding. Write report/findings.
- **Stage 8 (both customers, unblock + post-unblock messages):**
  - `c-kiko`: provider profile still shows `You blocked this provider`; tap **Unblock** -> verify `Provider unblocked` and the blocked card clears; Settings -> Blocked accounts is empty; open chat and send exactly `Pair A c-kiko after provider unblock`; verify sent once. Write report/findings.
  - `c-lani`: open chat; verify the partner messages after unblock arrived (`Pair B p-tomas post-unblock message` and `Pair B p-tomas post-booking-unblock message`) and reply exactly `Pair B c-lani after unblock reply`; verify sent once. Write report/findings.
- **Stage 10A (c-lani only, partner offline, camera-denial fallback):** In the terminal run: `adb shell pm clear-permission-flags com.gotchu.mobile.v1 android.permission.RECORD_AUDIO user-fixed user-set`, then `adb shell pm grant com.gotchu.mobile.v1 android.permission.RECORD_AUDIO`, and verify from `adb shell dumpsys package com.gotchu.mobile.v1` that RECORD_AUDIO is granted. Then `adb shell pm revoke com.gotchu.mobile.v1 android.permission.CAMERA`. Open the IN_PROGRESS consultation booking -> `Join video call`; allow microphone if prompted and **deny camera** at the OS prompt. Expect the call/ringing screen with camera fallback copy (`Camera access needed`, explanation, `Continue without camera`), no crash. Tap `Continue without camera` if present, confirm call controls stay visible, then `Hang up`/`End call`. Restore camera with `adb shell pm clear-permission-flags com.gotchu.mobile.v1 android.permission.CAMERA user-fixed user-set` then `adb shell pm grant com.gotchu.mobile.v1 android.permission.CAMERA` and verify via dumpsys. Report exact copy/screenshots. Write report/findings.
- **Stage 10B (c-kiko) / 10C (c-lani) — connected video call:** stay in the consultation chat, poll with `sleep 10` + `screen.py` until the partner posts `CALL READY` (max 10 minutes; refresh/reopen chat if needed). Then open the IN_PROGRESS consultation booking -> `Join video call` (or chat call -> `Video call`) and wait for the partner to answer (test ring timeout is 30 seconds). Once connected, verify the active-call overlay, visible remote video, local preview, Mute/Unmute (`Mute`/`Unmute`), camera off/on (`Turn camera off`/`Turn camera on`), Minimize/Restore if reachable, and keep the call connected at least 15 seconds before tapping `Hang up`. Test max call duration is 120 seconds, so end promptly after checks. `c-lani` is hesitant: note any hesitation/confusion about the call control or labels before tapping. If the call is missed, report exact timing/screens and wait for coordinator retry instructions. Write report/findings.

### Pass 17 dispatch - Stage 2 (customers: c-kiko, c-lani)

Run **Stage 2 (customer side)** only for both customers. `c-kiko`: fresh register via `+639171234587` / OTP `123456`, find **Migs Agent Consultation** (Consultation, online), book earliest offered consultation slot within next 72h, pay QR Ph sandbox, verify receipt + Awaiting Provider. `c-lani`: fresh register via `+639171234588` / OTP `123456`, find **Tomas Agent Consultation**, read details, start checkout and back out once before paying, return and re-check/re-pick the slot, then book earliest offered slot within next 72h, pay QR Ph sandbox, verify receipt + Awaiting Provider. Follow the Stage 2 script above; no chat actions yet. Write `results/<persona>/report.md` + `findings.json` before budget ends.

### Pass 17 dispatch - Stage 4 (customers: c-kiko, c-lani)

Run **Stage 4 (customer side)** only. `c-kiko`: open Messages/Chat, verify unread + partner greeting `Pair A p-migs greeting to c-kiko`, open thread (unread clears), verify empty/whitespace input does not send, send exactly `Pair A c-kiko reply to p-migs` once (confirm composer stays visible above the keyboard while typing), report the partner greeting as a message: reason `Spam or scam`, details `Pair A report message test`, verify reason required + `Report submitted`. `c-lani`: same for greeting `Pair B p-tomas greeting to c-lani`, reply `Pair B c-lani reply to p-tomas`, then header options -> Report conversation: reason `Something else`, details `Pair B report conversation test`, verify validation + `Report submitted`. Quick re-check of Stage 2 fixes: on Provider Profile the featured service title is not truncated when selected and coverage reads `Coverage — Nationwide online service` (no `Serves 1 city` + `Nationwide` contradiction). Leave threads. Write `report.md` + `findings.json`.

### Pass 17 dispatch - Stage 6 (customers: c-kiko, c-lani)

Run **Stage 6 (customer side)** only. `c-kiko`: verify partner reply `Pair A p-migs second reply to c-kiko`; chat options -> Block user (Cancel first, then confirm); verify banner, disabled composer, history; banner Unblock -> composer enables; send exactly `Pair A c-kiko post-unblock message` once; then open provider profile, scroll to bottom -> Block provider (Cancel first, then confirm); verify `Provider blocked` + blocked card/Unblock; Settings -> Blocked accounts lists the provider; open chat and confirm shared blocked state disables composer; leave provider block active. `c-lani`: open thread (blocked by partner): history visible, own-block banner absent, composer appears enabled; send exactly `Pair B c-lani blocked send attempt` once and wait 3-5s for the inline amber error near/above composer (expected `You cannot message this user`); confirm draft clears, no new bubble persisted, no crash; record exact banner copy; do not retry in a loop. Re-check report fix on one customer: after Stage 4 report, re-open the Report sheet for the same target and confirm reason choices still show (no blank dead-end), hint `Choose a reason to enable submit.` appears with no reason, and reason rows/buttons are >=48dp. Write `report.md` + `findings.json`.

### Pass 17 dispatch - Stage 8 (customers: c-kiko, c-lani)

Run **Stage 8 (customer side)** only. `c-kiko`: open provider profile (Migs Agent Consultation) - still shows `You blocked this provider`; tap Unblock -> verify `Provider unblocked` and blocked card clears; Settings -> Blocked accounts is empty; open chat and send exactly `Pair A c-kiko after provider unblock` once; verify sent. `c-lani`: open chat; verify both messages from Tomas Agent Consultation arrived: `Pair B p-tomas post-unblock message` and `Pair B p-tomas post-booking-unblock message`; reply exactly `Pair B c-lani after unblock reply` once; verify sent. Write `report.md` + `findings.json`.
