# Gotchu setup notes

Runner repo: https://github.com/gotchu-ph/mobile-agent-testers (public)

## Secrets to set in this repo

Set via GitHub repo Settings -> Secrets and variables -> Actions, or `gh secret set` from
`C:\Gotchu\mobile-agent-testers`.

| Secret | Value | Notes |
| --- | --- | --- |
| `GOTCHU_CUSTOMER_ENV` | test `.env` lines for `customer` | Written to app `.env` before prebuild. Test values only; never prod keys, never logs. |
| `GOTCHU_PARTNER_ENV` | test `.env` lines for `partner` | Same, for partner. |
| `LLM_API_KEY` | OpenCode Go API key | Set. Recommended model: `opencode:opencode-go/deepseek-v4.1-flash` (vision, $0.15/$0.60, $0.003 cache read). |
| `SOURCE_REPO_TOKEN` | read-only token for both private app repos | Set. Needs read access to `gotchu-ph/gotchu-customer-mobile` and `gotchu-ph/gotchu-partner-mobile`. |
| `ARTIFACT_PASSPHRASE` | generated random passphrase | Set. |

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
```
# Do not set EXPO_UNSTABLE_METRO_OPTIMIZE_GRAPH / EXPO_UNSTABLE_TREE_SHAKING in the
# tester env: the graph optimizer drops NativeWind's compiled global.css, making
# GluestackUIProvider throw on darkMode at launch.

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
  -f model=opencode:opencode-go/deepseek-v4.1-flash

gh workflow run agent-testers.yml \
  -f source_repo=gotchu-ph/gotchu-partner-mobile \
  -f app_dir=. -f app_id=com.gotchu.partner.v1 \
  -f android_personas=p-ana,p-ben -f ios_personas=none \
  -f brief=briefs/gotchu-partner.md \
  -f model=opencode:opencode-go/deepseek-v4.1-flash
```

Collect each run on this PC (Git Bash):

```bash
bash scripts/collect.sh <run_id>
```

## Skip the Android build (reuse a previous APK)

Every dispatch builds the app from scratch (~12 min). When only the backend, briefs or
personas changed, reuse the artifact of a previous run from this repo:

```bash
gh workflow run agent-testers.yml \
  -f source_repo=gotchu-ph/gotchu-partner-mobile -f app_dir=. \
  -f app_id=com.gotchu.partner.v1 -f android_personas=p-ana,p-ben \
  -f ios_personas=none -f brief=briefs/gotchu-partner.md \
  -f reuse_run_id=<previous_run_id>
```

`build-android` is skipped and the `app-android` artifact is downloaded from that run.
The workflow refuses a stale artifact: `build-meta.json` must name the same `source_repo`
and `app_id`, and the build commit must equal the source repo's current commit for `ref`
(empty = default branch). If the app repo moved since that run, drop `reuse_run_id` to
rebuild. Artifacts are kept 3 days, so only recent runs can be reused. Runs dispatched
before this feature existed have no `build-meta.json` and cannot be reused.

## Pass 15 wave (new 4+4 personas)

Additive roster in `personas.json`: customer `c-troll,c-hacker,c-ron,c-rosa`;
partner `p-carlo,p-troll,p-hacker,p-rod`. Pass 15 checks live in the briefs and
supersede the Pass 14 matrix for these 8 only.

Dispatch order (reuse candidate runs: customer `51267031058`, partner
`51264018248`; verify artifacts are still within 3 days and source HEAD matches
the pinned build commit before reuse, otherwise rebuild):
1. `p-carlo` alone on partner, confirm storefront/service/availability live.
2. `c-troll` alone on customer, find `Carlo's Rush Home Fix` via Rush, book
   (expected Awaiting Provider), sandbox-pay if required, cancel in-app.
3. Batch 3a: `c-ron` + partner `p-troll,p-hacker,p-rod`.
4. Batch 3b: `c-rosa,c-hacker`.

```bash
gh workflow run agent-testers.yml \
  -f source_repo=gotchu-ph/gotchu-partner-mobile -f app_dir=. \
  -f app_id=com.gotchu.partner.v1 -f android_personas=p-carlo \
  -f ios_personas=none -f brief=briefs/gotchu-partner.md \
  -f reuse_run_id=51264018248
```

## Known prerequisites / test data

- Backend `%gcp-test` enables test-account OTP (`GOTCHU_TEST_ACCOUNT_ENABLED=true`, fixed
  code `123456`) for `+639171234567`..`+639171234592` after the backend test pipeline deploys.
  Persona phones use the tester batch `+639171234573`..`+639171234592`.
  Pass 14: `c-pia` 573, `c-jojo` 574, `p-ana` 575, `p-ben` 576, `c-hesitant` 577.
  Pass 15 new wave: `c-troll` 578, `p-troll` 579, `c-hacker` 580, `p-hacker` 581,
  `c-ron` 582, `p-rod` 583, `c-rosa` 584, `p-carlo` 585.
  Pass 16: `c-tess` 586; `587`-`592` remain reserved (`p-bonus` fallback 587 only if needed).
  Existing review numbers 567-572 remain valid.
- NextPay dev/sandbox tooling is enabled in `%gcp-test` (payment is sandbox mode).
- TRTC calls and FCM push are in scope: paired runs should test TRTC call start/answer/end and
  booking/chat push notifications on the Android emulator with Google APIs.
- For a paired customer ↔ partner booking, the customer needs the partner's generated business
  name or provider id. Use a staged run (partner stage first) and copy the value into the customer
  brief/prompt.

## Pass 16 wave (rewards, referrals, permission recovery)

New customer persona `c-tess` (phone 586) in `personas.json`; Pass 16 checks live in the briefs
and supersede older matrices for p-rod, p-troll, c-ron, c-tess only. Runs are serial per phase
because incentive config and referral reward state are staged between dispatches (see
`plans/mobile-agent-testers-pass16-rewards-permissions.md`):
1. Apply active incentive fixture (`_docs/mobile-agent-testers-fixture-pass-16.py apply-incentive-active`)
   then dispatch partner `p-rod`; collect.
2. Switch config to paused (`apply-incentive-paused`) then dispatch partner `p-troll`; collect.
3. Dispatch customer `c-tess` (registration code `FQ4B2J` + permission matrix); collect and
   confirm referral link in DB.
4. Run `apply-referral-reward` fixture then dispatch customer `c-ron`; collect.
5. `cleanup` fixture after reruns; update `_docs/mobile-agent-testers-plan.md`.

Dispatch example (rebuild because app heads moved; do not reuse old builds):

```bash
gh workflow run agent-testers.yml \
  -f source_repo=gotchu-ph/gotchu-partner-mobile -f app_dir=. \
  -f app_id=com.gotchu.partner.v1 -f android_personas=p-rod \
  -f ios_personas=none -f brief=briefs/gotchu-partner.md \
  -f model=opencode:opencode-go/deepseek-v4.1-flash
```

Use `source_repo=gotchu-ph/gotchu-customer-mobile`, `app_id=com.gotchu.mobile.v1`,
`android_personas=c-tess` (+ `c-ron` later) for customer runs. Permission test commands and
fixture details are in the Pass 16 plan; never run fixture SQL/script against production.

## Pass 17 wave (paired consultation chat, reporting, blocking + video call)

New personas in `personas.json`: customers `c-kiko` (587), `c-lani` (588); partners `p-migs` (589, `Migs Agent Consultation`), `p-tomas` (590, `Tomas Agent Consultation`). Pair A = normal customer + normal partner; Pair B = hesitant customer + hesitant partner. Both pairs are online **Consultation** with a real connected VIDEO call. Plan: `plans/mobile-agent-testers-pass17-chat-blocking-pairs.md`; fixture/status helper: `_docs/mobile-agent-testers-fixture-pass-17.py` (`preflight`, `status`, `verify-stage S1..S10C`, `cleanup`). Briefs `briefs/gotchu-customer.md` and `briefs/gotchu-partner.md` contain the exact stage messages/report reasons; update the "Pass 17 dispatch" note before each stage dispatch.

Stages are serial except concurrent call windows: Stage 1 partner (`p-migs,p-tomas`) -> Stage 2 customer (`c-kiko,c-lani`) -> Stage 3 partner -> Stage 4 customer -> Stage 5 partner -> Stage 6 customer -> Stage 7 partner -> Stage 8 customer -> Stage 9 partner -> poll `verify-stage S9` (async `BookingChatObserver` sync) -> Stage 10A `c-lani` camera denial -> Stage 10B concurrent `c-kiko` + `p-migs` call window -> Stage 10C concurrent `c-lani` + `p-tomas` call window -> `verify-stage S10C`, `cleanup`.

Incoming call answer uses `python3 scripts/android/watch_call.py --timeout 100` (allowed in `run_agent.sh`); test chat service ring timeout is 30s and max call duration is 120s. Call-window dispatches pass `reuse_run_id` for the most recent verified build run of each app at the same SHA. Test chat service is `https://gotchu-chat-service-test-utnsevkoja-as.a.run.app` (health `/q/health`); `TRTC_SDK_SECRET_KEY` is set in the test revision and `TRTC_SDK_APP_ID` relies on the app config default `20048929`.

Example stage dispatch:

```bash
gh workflow run agent-testers.yml \
  -f source_repo=gotchu-ph/gotchu-partner-mobile -f app_dir=. \
  -f app_id=com.gotchu.partner.v1 -f android_personas=p-migs,p-tomas \
  -f ios_personas=none -f brief=briefs/gotchu-partner.md \
  -f model=opencode:opencode-go/deepseek-v4.1-flash
```
