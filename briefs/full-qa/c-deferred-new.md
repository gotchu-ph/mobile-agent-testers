# Deferred-minors device QA - c-qa-new (100%)

Read `AGENT_BRIEF.md` and `briefs/full-qa/runtime-state.json` first. Sign in with `+639171234603` and OTP `123456`. Accept Privacy Policy/legal re-consent when prompted. Test stack only. Capture screenshots, report PASS/FAIL per item, separate product defects from fixture/harness issues.

## Account
- Customer `c-qa-new` at 100% font on fresh install. Do not delete the account.

## Mission
1. **C5 post-consent first tab taps**: Right after accepting the Privacy Policy/legal gate on this fresh install, immediately tap the Bookings tab once, then Chat/Activity/Profile tabs. The first tap must navigate immediately (no ignored/dead first tap or stale overlay). Also verify the gate unmounts and does not block taps.
2. **C8 Profile sub-screen Back**: Open Profile -> Edit profile, Saved addresses, Notification preferences, Blocked accounts, Security (and legacy password-security if reachable). Use both header Back and hardware Back from each: must return to Profile consistently, not Home/blank/stale.
3. **C9 Promo Off target (fixed rerun)**: In Notification preferences, turn Offers & promos On, inspect Daily/Weekly/Off chips: all >=48dp in both dimensions; tap Off and confirm the master switch reads Off and the cadence chip row collapses (consistent with fresh Off state). Save/reopen to confirm. Leave it Off.
4. **C10 controls (fixed rerun)**: In Create ticket Report a bug, Description and Steps to reproduce fields must be >=48dp tall; schedule date/time cells and Browse as guest/back-to-menu controls >=48dp.
5. **C2/C3 100% sanity**: Search results/service rows show full names; Create ticket Description/Attachments scroll clear of footer.

## Reporting
Use ~60-80 actions max. Write `results/c-qa-new/report.md` and `findings.json`; list each numbered item PASS/FAIL/BLOCKED with screenshot numbers.
