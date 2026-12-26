# FULLQA p-qa-owner-a - Wave A

Read `AGENT_BRIEF.md` and `briefs/full-qa/runtime-state.json` first. Use only test data from that file. If the app is signed out, sign in with this slot's phone and OTP `123456` (accept Privacy Policy/legal re-consent if prompted). Never delete data/accounts outside your stated scope; leave destructive actions for the last step. Report product defects, fixture/harness failures and blocked steps; separate fixture issues from product bugs. Capture screenshots for every action.

## Account and role
- App: partner; phone `+639171234597`; role: OWNER of isolated business FULLQA Owner A Services (B1).
- Fixture IDs, booking/service names, business names and phone `+639171234607` (when applicable) are in `briefs/full-qa/runtime-state.json`. Use the exact slot entry. Never use production or another slot's account.

## Mission
Mission A (owner setup/storefront):
1. Launch -> partner onboarding/privacy/coach marks if fresh; reach Home. Inspect Home checklist, coach marks Skip/Next/Done, availability header, notifications entry, 50dp targets.
2. Business tab: Business profile view/edit fields, storefront preview, catalog/service groups/service creator and editor, service questions, extra charges list/editor (create/test draft if safe or verify existing seeded service). Check validation, keyboard, Back, empty states.
3. Coverage page; availability page; block-date and block-window date/time pickers (open and cancel safely).
4. Settings: profile/business details; documents/reupload page; upgrade page; sworn-declaration page. Do not submit real legal declarations or delete data. Confirm surfaces/role navigation. Note any cut text, overlap, target <48dp, misleading copy or crash.

## Reporting
Use about 90-120 actions max; stop early only on blocker twice or when scope is complete. Write `results/<persona>/report.md` and `findings.json` per `AGENT_BRIEF.md`. State explicitly which mission items passed, failed, or were blocked/not reachable. Mark fixture/harness failures separately from product bugs.
