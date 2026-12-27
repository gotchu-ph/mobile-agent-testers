# Deferred-minors device QA - c-qa-new (100%)

Read `AGENT_BRIEF.md` and `briefs/full-qa/runtime-state.json` first. Sign in with `+639171234603` and OTP `123456`. Accept Privacy Policy/legal re-consent when prompted. Test stack only. Capture screenshots, report PASS/FAIL per item, separate product defects from fixture/harness issues.

## Account
- Customer `c-qa-new` at 100% font on fresh install. Do not delete the account.

## Mission
1. **C5 post-consent first tab taps**: Right after accepting the Privacy Policy/legal gate on this fresh install, immediately tap the Bookings tab once, then Chat/Activity/Profile tabs. The first tap must navigate immediately (no ignored/dead first tap or stale overlay). Also verify the gate unmounts and does not block taps.
2. **C8 Profile sub-screen Back**: Open Profile -> Edit profile, Saved addresses, Notification preferences, Blocked accounts, Security (and legacy password-security if reachable). Use both header Back and hardware Back from each: must return to Profile consistently, not Home/blank/stale.
3. **C9 Promo Off target**: In Notification preferences, inspect Offers & promos switch/row and each cadence option (Daily/Weekly/Off). Row/options must be >=48dp; tapping the row once toggles as expected (leave it off or on safely).
4. **C10 controls**: In auth/onboarding (if reachable before sign-in or sign-out briefly), Browse as guest/back-to-menu control >=48dp; schedule step date/time cells >=48dp; Create ticket fields/buttons >=48dp; Filter chips/rows >=48dp.
5. **C2/C3 100% sanity**: Search results/service rows show full names; Create ticket Description/Attachments scroll clear of footer.

## Reporting
Use ~60-80 actions max. Write `results/c-qa-new/report.md` and `findings.json`; list each numbered item PASS/FAIL/BLOCKED with screenshot numbers.
