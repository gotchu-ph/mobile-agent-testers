# FULLQA post-wave legal re-consent check - c-qa-service

Read `AGENT_BRIEF.md` first. Use only the test account for this slot: customer phone `+639171234605`, OTP `123456`. Never use production.

## Mission
1. Launch the app and sign in (OTP `123456`) if signed out.
2. A required Privacy Policy re-consent gate should appear for the newly published test version. Capture the gate and confirm its title/body references the updated Privacy Policy.
3. Accept the Privacy Policy gate. Open Profile > Legal/Privacy Policy and confirm the in-app Privacy Policy now shows the new test version content (`FULLQA test legal update`, last updated 27 December 2026).
4. Confirm Home loads normally after accepting. Do not change bookings, wallet, calls or accounts.

## Reporting
Use at most ~30 actions. Write `results/c-qa-service/report.md` and `findings.json` per `AGENT_BRIEF.md`. State explicitly whether the new Privacy Policy re-consent gate appeared and whether accepting it succeeded.
