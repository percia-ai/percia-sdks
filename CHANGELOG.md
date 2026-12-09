# Changelog

Per-package changelogs: [typescript](typescript/CHANGELOG.md), [cli](cli/CHANGELOG.md), [python](python/CHANGELOG.md).

## Unreleased

- Synced with the live API document of 2026-12-09 (173 operations): new `putSiteZone` (`PUT /sites/{id}/zones/{zoneId}`) and `deleteSiteZone` (`DELETE /sites/{id}/zones/{zoneId}`), and clearer descriptions on `getCameraWhipUrl`, `createLinkCamera`, `sendTalkMessage`, `startTalkHandsfree`, `createTalkMicToken` and `startTestRun`. Package metadata (author and support email) now points at support@percia.ai. No other API or behaviour change.

## 0.5.0 (2026-12-05)

- Synced with the live API document of 2026-12-05 (171 operations): Live (Beta) sessions on your own cameras: `startLiveSession` (`POST /live/sessions`), `listLiveSessions`, `getLiveSession`, `listLiveSessionEvents`, `askLiveSession` (ask what the camera sees now) and `stopLiveSession`. New error codes: `live_busy`, `live_limit`, `live_starting`, `live_disabled`, `camera_not_found`, `session_ended`. Additive: no operation removed or renamed.

## 0.4.0 (2026-12-05)

- Synced with the live API document of 2026-12-05 (165 operations): new reads on your own watches (any account, `watches:read`): `getWatchState`, `getWatchStatistics`, `getWatchGaps`, `getWatchCapabilities`, `getWatchEpisode`, `getWatchProofs` and `getEventProof` (`GET /watches/{id}/state` and siblings). A watch whose engine does not report a kind answers `available: false` with a `reason`. Additive: no operation removed or renamed.

## 0.3.6 (2026-12-04)

- New optional `engine` on create watch (Python `watches.create(body, engine=...)`, TypeScript `watches.create(body, { engine })`, CLI `percia watches create --engine <line>`), plus `engine_of` / `engineOf` to read it back. It is not in the public OpenAPI description (the generated types are unchanged): accounts with engine access choose an engine line such as `preview-211` (Percia 2.0.11, engine release `v2-0.12.0`) or `standard`; other accounts get 400 `invalid_request`. See "Choosing an engine" in each README. No API sync in this release (still the 0.3.5 spec).

## 0.3.5 (2026-11-27)

- Synced with the Percia API (146 operations). Deploying a published agent to a watch (`agentId`, `agentVersion`) works again: its concerns are what the watch judges, and a version a watch cannot run answers 422 `agent_deploy_unavailable`, also from `POST /api/agents/{id}/publish` when a watch follows the latest. Create can answer 400 `agent_not_published`. Redeeming a used-up code answers 409 `code_fully_claimed` (new error code). `percia watches create --help` describes `--agent` / `--agent-version` as available again.

## 0.3.4 (2026-11-27)

- Synced with the Percia API (146 operations). `PATCH /api/watches/{id}` takes `acknowledgeUnsupported`; a new `goal` is read by Percia before anything changes, so the update can fail with 409 `unsupported_not_acknowledged`, 422 `clarification_needed` / `draft_refused` / `draft_multi_watch`, 429 `rate_limited` or 503 `layer_*`, and then nothing changes. Deploying an agent to a watch (`agentId`, `agentVersion`) is switched off: 422 `agent_deploy_unavailable` (new error code). `percia watches create --help` says that `--agent` / `--agent-version` are not available (the API answers 422 `agent_deploy_unavailable`).

## 0.3.3 (2026-11-27)

- Synced with the Percia API (146 operations): new `GET /api/whoami` (`getWhoami`), which any valid API key, OAuth access token or session passes; OAuth descriptions and the `judging` state text updated. New convenience call `whoami()`: TypeScript `client.account.whoami()`, Python `client.account.whoami()` (sync and async). `percia whoami` now shows the identity from that route (account, key or app name, scopes) and adds `identity` to `--json`.

## 0.3.2 (2026-11-27)

- Synced with the Percia API after the Percia 2.0-only cleanup (145 operations). Removed from the generated models: `interpret`, `concerns`, `acknowledge`, `interpretation` and `runtime: "core"` on create and update watch (the API refuses them with 422 `invalid_request`; a goal is read by Percia's layer and an unclear one answers 422 `clarification_needed`, answered through the draft routes), `ephemeral` and `expiresAt` on watch reads, and the emailed-manage-link operation `getManagedWatch` (`GET /api/manage/{token}`, now 404). Request and response summaries match the live API text.
- CI: the Python matrix runs on `ubuntu-24.04` (Python 3.9 is not on `ubuntu-latest` any more), and the npm release workflow publishes only when the repository variable `NPM_TRUSTED_PUBLISHING` is `true` (it is not set up yet, releases are published by hand).

## 0.3.1 (2026-11-27)

- Metadata release of `@percia/sdk`, `@percia/cli` and `percia` (author, homepage https://www.percia.ai, bugs, repository, license); no code change.

## 0.3.0 (2026-11-27)

- First public release on npm (`@percia/sdk`, `@percia/cli`) and PyPI (`percia`).

- Synced with the current Percia API (146 operations). `GET /api/plan` (and MCP `whoami`) carry the billing block (`label`, `freeMinutesLeft`, `creditMinutes`, `canStartWatches`, `howCharged`, `nextStep`, ...); cameras carry `deviceKind` (`phone | tablet | computer | null`). TypeScript: `account.billing()`, `billingOf`, `describeBilling`, `cameras.create(name, { deviceKind })`. Python: `account.plan/usage/billing`, `billing_of`, `describe_billing`, `cameras.create(name, device_kind=)`. CLI: `percia plan`, a billing block in `whoami`, `cameras add --device-kind`.
- `percia listen`, the local-development webhook forwarder, runs on the developer event feed `GET /api/events/stream` (SSE): events arrive live, are POSTed to a local URL signed exactly like real webhooks, and the CLI reconnects with `Last-Event-ID`, backs off, honours `Retry-After` and dedupes on `eventId`. SDK: `events.stream()` in TypeScript and Python (sync and async).
- Camera push for cameras on a private network: SDK methods in both languages (`registerPush`, `rotateToken`, `revokeToken`, `status`, `bulk`), publish-command helpers, `percia cameras push|token|status`, Postman entries and `examples/scripts/push-lan-camera`.
- Initial release of the monorepo: pinned OpenAPI document, TypeScript SDK, Python SDK, CLI, Postman/Insomnia, examples, CI and release workflows.
