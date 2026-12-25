# Persona test checklist — run one persona per dispatch

Env: backend test (`gotchu-ph-test`), OTP `123456`, sandbox payments. Partner fresh
registrations auto-approve; stale under-review accounts must be deleted and re-registered.
Seed test images before uploads: `adb shell screencap -p /storage/emulated/0/Pictures/test-doc-N.png`
+ scan broadcast (camera-only slots: capture the virtual scene).

Verified env state (DB/API crosscheck 2026-12-22): payments OK (escrow HELD→RELEASED),
vouchers seeded (2 campaigns, QA codes), promotions unseeded (0), incentive campaigns
unseeded (0; config present), payouts untested (0 withdrawals). Test incentive/promotion
flows only after seeding.

## c-pia — standard customer (Manila, Pixel 6)
- [ ] Onboarding slides, phone + OTP sign-in (fast entry too)
- [ ] Home/categories, provider search + profile
- [ ] Address add/edit, schedule/date selection
- [ ] Booking + QR Ph sandbox payment, receipt
- [ ] Bookings list/detail, chat, notifications settings
- [ ] Profile, delivery health (push registration no longer 500s)

## c-jojo — edge cases (Cebu, small phone, dark, 130% font)
- [ ] Invalid phone/OTP, back nav, double taps
- [ ] Large-text layout clipping checks
- [ ] Permission denial paths (location, notifications, camera)
- [ ] Long text in notes/name fields
- [ ] Background/foreground mid-flow

## c-hesitant — behavior (Quezon City, Pixel 7)
Phase 1 hesitant:
- [ ] Compare ≥2 providers/services; note hesitation triggers
- [ ] Reach checkout, abandon before paying
Phase 2 undecisive:
- [ ] Flip provider/service/address/schedule mid-flow; check state loss
- [ ] Complete booking + sandbox pay
Phase 3 canceller:
- [ ] Cancel paid booking; record penalty/refund wording vs actual settlement
- [ ] If budget allows: second booking cancelled near appointment; compare penalty
- [ ] Wallet/bookings/chat state after cancellation

## p-ana — partner registration + storefront (Manila, Pixel 7)
- [ ] Register Business (docs via seeded gallery, camera-only ID capture)
- [ ] Auto-approved → business profile, create service, weekly availability, blocks
- [ ] Storefront preview opens
- [ ] Terms, submission, dashboard sanity

## p-ben — partner ops (Davao, dark, 130% font)
- [ ] Registration/Individual variant, sworn declaration
- [ ] Services/catalog, coverage, availability edits
- [ ] Job alerts (if a booking targets this provider), accept/decline
- [ ] Wallet/cash-in (sandbox), payouts, earnings
- [ ] Support tickets, settings/security (PIN/lock)

## Pass 15 new wave (phones 578-585, OTP 123456)

## c-troll — customer spam + Rush (Tacloban, Pixel 6, 100%, light, 578)
- [ ] Spam caps: ~5 OTP resends, 6 wrong OTP, 10 voucher applies, 5 repeated submits
- [ ] Stop at first lockout/rate-limit; record exact message and recovery
- [ ] Find Carlo's Rush Home Fix via Rush; book earliest slot (expected Awaiting Provider)
- [ ] Sandbox pay if needed, cancel in-app, record refund/penalty/state

## p-troll — partner spam (Cebu, Pixel 7, 100%, light, 579)
- [ ] Fresh workspace Troll's Agent Stress Test
- [ ] Spam caps: ~5 OTP resends, 6 wrong OTP, 5 withdraw/submit, 5 rapid repeats
- [ ] Stop at first lockout; report duplicate/silent failures

## c-hacker — customer black-box security (Manila, Pixel 6, 100%, dark, 580)
- [ ] Own account/device/ADB only; no API/DB/cloud/other accounts
- [ ] App-lock/PIN bypass, back/deep-link leaks, malformed/long input
- [ ] Repeated auth/OTP, dev-tools exposure, stale session, notification/clipboard privacy
- [ ] Report exact repro/screenshots/impact vs intentional test tooling

## p-hacker — partner black-box security (Manila, Pixel 7, 100%, dark, 581)
- [ ] Fresh workspace Hacker's Agent Security Test; own account only
- [ ] App-lock/PIN bypass, back/deep-link leaks, malformed/long input
- [ ] Repeated auth/OTP, dev-tools exposure, stale session, notification/clipboard privacy
- [ ] Restricted payout/staff/staff-invite actions; report repro/impact

## c-ron — plain-English customer (Lipa City, Pixel 5, 115%, light, 582)
- [ ] Complete one booking end to end with sandbox payment
- [ ] Report jargon, unclear errors, hidden next steps, labels to guess

## p-rod — plain-English partner (Iloilo City, Pixel 5, 115%, light, 583)
- [ ] Fresh/working workspace Rod's Agent Home Services
- [ ] Complete one core management task (profile/service/availability/wallet)
- [ ] Report jargon, unclear errors, hidden next steps

## c-rosa — fresh customer, small phone 130% (Tacloban, Nexus 5, light, 584)
- [ ] Fresh registration (auto-KYC expected)
- [ ] Complete one booking with sandbox pay (p-carlo if offered, else seeded provider)
- [ ] Note cut/hidden text, keyboard/footer issues, unclear labels

## p-carlo - fresh available provider (Tacloban, Pixel 6, 100%, light, 585)
- [ ] Fresh workspace Carlo's Rush Home Fix; clean storefront/service
- [ ] Publish weekly availability covering current/next Manila-time window
- [ ] Leave clean and AVAILABLE for c-troll Rush booking (no delete/pause)

## Pass 16 wave (rewards, referrals, permissions; phones 583/579/582/586, OTP 123456)

## c-tess - fresh customer referral registration + permissions (Cebu, Pixel 6 Android 13, 115%, light, 586)
- [ ] Register fresh with OTP 123456 using referral code FQ4B2J; review shows code
- [ ] Profile -> Referrals shows Referral linked, code hidden, plain copy, no raw UUID/enum
- [ ] Permission matrix: location, camera/photos, notifications deny/blocked/Open settings/grant-return
- [ ] Settings -> App permissions rows/status/guidance; restore all grants

## p-rod - active incentive claim (Iloilo, Pixel 5 Android 12, 115%, light, 583)
- [ ] Business -> Incentives: quests, seasonal campaign 1/1 Complete, reached tier Ready to claim, higher tier Locked
- [ ] Claim dialog Cancel then Claim; pending cannot double submit; claimed not tappable
- [ ] Wallet balance increases by payout, ledger row shows incentive reward, notification if present
- [ ] >=48dp targets and plain-English copy at 115%

## p-troll - paused incentives + partner permissions (Cebu, Pixel 7 Android 14, 100%, light, 579)
- [ ] Incentives paused banner; reached reward Locked, no claim dialog
- [ ] Location foreground deny/blocked/Settings/grant-return
- [ ] Background location card guide, denied/blocked/grant; stop sharing after
- [ ] Camera/photos alternate path; notifications off/fallback/Open settings/grant; App permissions rows
- [ ] Best-effort microphone call fallback; clear permission flags and restore grants

## c-ron - referrer UI, share, errors, reward voucher (Lipa City, Pixel 5 Android 12, 115%, light, 582)
- [ ] Referrals: honest copy, Invited/Rewarded counts matching brief, Rewards "Voucher issued" not raw ISSUED, ₱50
- [ ] Share sheet honest message with code FQ4B2J
- [ ] Error alerts: own code, invalid code, another valid code after service history; no state change
- [ ] My Vouchers shows Referral Reward ₱50 voucher readable with expiry

## Pass 17 wave (paired consultation chat/report/block/video; phones 587-590, OTP 123456)

## c-kiko - normal customer, Pair A with p-migs (Tacloban, Pixel 6 Android 13 100%, light, 587)
- [ ] Fresh register; book Migs Agent Consultation (online consultation slot, QR Ph sandbox)
- [ ] Chat reply, empty-input check, Report message (Spam or scam)
- [ ] Block/unblock from chat; Block provider from profile; unblock from profile + Blocked accounts; post-unblock message
- [ ] Connected video call via booking `Join video call` (remote video, Mute, camera, Hang up)

## c-lani - hesitant customer, Pair B with p-tomas (Tacloban, Pixel 5 Android 12 115%, light, 588)
- [ ] Fresh register; read Tomas Agent Consultation, start checkout, back out once before paying, recheck/re-pick slot, then pay
- [ ] Chat reply, empty-input check, Report conversation (Something else)
- [ ] Blocked-side send shows inline amber error, no delivered bubble; reply after unblock
- [ ] Camera-denial fallback (`Camera access needed`, Continue without camera) and restore camera grant
- [ ] Connected video call via booking `Join video call`

## p-migs - normal partner, Pair A with c-kiko (Tacloban, Pixel 7 Android 14 100%, light, 589)
- [ ] Fresh register `Migs Agent Consultation`; create Consultation service; leave Verified + Available
- [ ] Accept booking, greeting, chat reply, Report message (Harassment or bullying)
- [ ] Blocked-side send shows inline amber error; Start consultation -> IN_PROGRESS
- [ ] Connected video call: CALL READY + watch_call.py accept, remote video, Mute, camera, Hang up

## p-tomas - hesitant partner, Pair B with c-lani (Tacloban, Pixel 6 Android 13 115%, light, 590)
- [ ] Fresh register `Tomas Agent Consultation`; review Consultation setup wording; create service; Verified + Available
- [ ] Review details before Accept; greeting; reply; Report conversation (Something else)
- [ ] Block user from chat; unblock from Settings + send; Block customer from booking details + unblock + send
- [ ] Review Start consultation wording; start -> IN_PROGRESS; connected video call via watch_call.py
