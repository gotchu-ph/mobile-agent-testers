# Gotchu setup notes

Runner repo: https://github.com/gotchu-ph/mobile-agent-testers (public)

## Secrets to set in this repo

Set via GitHub repo Settings -> Secrets and variables -> Actions, or `gh secret set` from
`C:\Gotchu\mobile-agent-testers`.

| Secret | Value | Notes |
| --- | --- | --- |
| `GOTCHU_CUSTOMER_ENV` | test `.env` lines for `customer` | Written to app `.env` before prebuild. Test values only; never prod keys, never logs. |
| `GOTCHU_PARTNER_ENV` | test `.env` lines for `partner` | Same, for partner. |
| `LLM_API_KEY` | OpenCode Go API key | Used with `model=opencode:opencode-go/<vision-model>`. |
| `SOURCE_REPO_TOKEN` | read-only token for both private app repos | Needs read access to `gotchu-ph/gotchu-customer-mobile` and `gotchu-ph/gotchu-partner-mobile` (code + Actions read for issue lookup if used). Fine-grained PAT: Contents: Read-only. |
| `ARTIFACT_PASSPHRASE` | generated random passphrase | Already set by setup if requested. |

Encryption key pair lives at `~/.mobile-agent-testers/gotchu-ph_mobile-agent-testers.pem`
(private, never commit) and `results_public.pem` in this repo (public key).

## App env secrets format

Generate from the test-only values (not the local `.env` verbatim because it has prod keys/dev URLs):

Customer `GOTCHU_CUSTOMER_ENV`:

```
EXPO_PUBLIC_API_ENV=test
EXPO_PUBLIC_API_URL_TEST=https://api-test.gotchu.ph/api/v1
EXPO_PUBLIC_CHAT_WS_URL_TEST=<customer test chat websocket url>
EXPO_PUBLIC_CHAT_API_URL_TEST=<customer test chat api url>
EXPO_PUBLIC_API_KEY_TEST_ANDROID=<customer test android api key>
EXPO_PUBLIC_ANDROID_CERT_SHA1=<android cert sha1>
EXPO_PUBLIC_MAPS_KEY_ANDROID=<maps android key>
EXPO_PUBLIC_TRTC_SDK_APP_ID=20048929
EXPO_UNSTABLE_METRO_OPTIMIZE_GRAPH=1
EXPO_UNSTABLE_TREE_SHAKING=1
```

Partner `GOTCHU_PARTNER_ENV`: same, but key is
`EXPO_PUBLIC_PARTNER_API_KEY_TEST_ANDROID=<partner test android api key>` and use the same
test service URLs/maps/cert values. Remote URLs must be public test endpoints (GitHub runners
cannot reach `10.0.2.2` or your PC).

## Run both apps in parallel

Pilot: customer personas `c-pia,c-jojo`, partner personas `p-ana,p-ben`, Android only.

```bash
gh workflow run agent-testers.yml \
  -f source_repo=gotchu-ph/gotchu-customer-mobile \
  -f app_dir=. -f app_id=com.gotchu.mobile.v1 \
  -f android_personas=c-pia,c-jojo -f ios_personas=none \
  -f brief=briefs/gotchu-customer.md \
  -f model=opencode:opencode-go/<vision-model>

gh workflow run agent-testers.yml \
  -f source_repo=gotchu-ph/gotchu-partner-mobile \
  -f app_dir=. -f app_id=com.gotchu.partner.v1 \
  -f android_personas=p-ana,p-ben -f ios_personas=none \
  -f brief=briefs/gotchu-partner.md \
  -f model=opencode:opencode-go/<vision-model>
```

Collect each run on this PC (Git Bash):

```bash
bash scripts/collect.sh <run_id>
```

## Known prerequisites / test data

- Backend `%gcp-test` already enables test-account OTP (`GOTCHU_TEST_ACCOUNT_ENABLED=true`,
  fixed code `123456`) for `+639171234567`..`+639171234572`, plus NextPay dev/sandbox tooling
  and Didit sandbox KYC workflow.
- Persona phones use that existing test-account whitelist. Expand the whitelist or clear test
  accounts if you need fresh partner registrations every run; confirm partner screening/KYC
  auto-approval in the test environment.
- For a paired customer ↔ partner booking, the customer needs the partner's generated business
  name or provider id. Use a staged run (partner stage first) and copy the value into the customer
  brief/prompt.
