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
