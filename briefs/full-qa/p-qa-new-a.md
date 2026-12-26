# FULLQA p-qa-new - Wave A

Read `AGENT_BRIEF.md` and `briefs/full-qa/runtime-state.json` first. Use only test data from that file. If the app is signed out, sign in with this slot's phone and OTP `123456` (accept Privacy Policy/legal re-consent if prompted). Never delete data/accounts outside your stated scope; leave destructive actions for the last step. Report product defects, fixture/harness failures and blocked steps; separate fixture issues from product bugs. Capture screenshots for every action.

## Account and role
- App: partner; phone `+639171234602`; role: NEW provider FULLQA New Provider Business (B6); invited_staff_phone +639171234607.
- Fixture IDs, booking/service names, business names and phone `+639171234607` (when applicable) are in `briefs/full-qa/runtime-state.json`. Use the exact slot entry. Never use production or another slot's account.

## Mission
Mission A (fresh provider onboarding):
1. Fresh launch: partner onboarding carousel, Privacy Policy gate, auth/phone/OTP `123456`. Do not register as existing business; register new business name from runtime-state.
2. Complete business registration path: onboarding type BUSINESS, categories, location picker/address, required documents (use synthetic camera/gallery test image if picker needs one; never real person), personal info, review/confirm, submit. Also inspect individual registration path if reachable without side effects; cancel before submit if needed.
3. Verify pending/screening/registration-pending status and privacy/legal pages as shown. Capture each step, validation errors, keyboard/Back/layout at 100%. Watcher checks new provider row/profile; admin agent may approve if needed.

## Reporting
Use about 90-120 actions max; stop early only on blocker twice or when scope is complete. Write `results/<persona>/report.md` and `findings.json` per `AGENT_BRIEF.md`. State explicitly which mission items passed, failed, or were blocked/not reachable. Mark fixture/harness failures separately from product bugs.
