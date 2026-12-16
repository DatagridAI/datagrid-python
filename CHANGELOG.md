# Changelog

## [0.18.0](https://github.com/DatagridAI/datagrid-python/compare/v0.17.0...v0.18.0) (2026-12-16)


### Features

* **api:** api update ([76cd902](https://github.com/DatagridAI/datagrid-python/commit/76cd9024326c24acbfe918fcf96a75362647e7df))
* **api:** api update ([6f65974](https://github.com/DatagridAI/datagrid-python/commit/6f6597465aa7dda46dd0fc635d6d7e30f150e127))
* **api:** api update ([0799e0a](https://github.com/DatagridAI/datagrid-python/commit/0799e0ad5155df3bcb478c65f304dea80062d87a))
* **api:** api update ([07df1e4](https://github.com/DatagridAI/datagrid-python/commit/07df1e4317f8fbf7d2afbb95a24007aac1cd71c8))
* **api:** api update ([1b7adde](https://github.com/DatagridAI/datagrid-python/commit/1b7adde8e3ba57a4d4b4120424db476aa158ed2d))
* **api:** api update ([240cbea](https://github.com/DatagridAI/datagrid-python/commit/240cbea6e2fe25c4402ecd48bb652c7846cb9383))
* **api:** api update ([726c7cf](https://github.com/DatagridAI/datagrid-python/commit/726c7cf566ba41a3febc7bd502c0e7f79f2f3d1f))
* **api:** api update ([8c99fb3](https://github.com/DatagridAI/datagrid-python/commit/8c99fb32df18b0bdcee5befeabc4a41a931affaf))
* **api:** api update ([f3a5966](https://github.com/DatagridAI/datagrid-python/commit/f3a5966dffe16754536689ed177eef2caaa8ce3e))
* **api:** api update ([9d45747](https://github.com/DatagridAI/datagrid-python/commit/9d45747825a9697d3808d663ef5a8e55ad545516))
* **api:** api update ([ec2eea3](https://github.com/DatagridAI/datagrid-python/commit/ec2eea344da2420cb3d7316b50e4ca746814a2eb))
* **api:** api update ([322dd37](https://github.com/DatagridAI/datagrid-python/commit/322dd37c716b36540fbb95282372bdc569609f65))
* **api:** api update ([c9c22ea](https://github.com/DatagridAI/datagrid-python/commit/c9c22ea10df51eeaec187f35a08ae4db58f18558))
* **api:** api update ([0788fc3](https://github.com/DatagridAI/datagrid-python/commit/0788fc3b0c7beafa9c3ef7b65888d4c70258eba8))

## [0.17.0](https://github.com/DatagridAI/datagrid-python/compare/v0.16.0...v0.17.0) (2026-11-05)


### Features

* **converse:** add skill_ids/slash_keys to public converse API ([7e3c30f](https://github.com/DatagridAI/datagrid-python/commit/7e3c30f8f036363b3d914f8c80854358a927a355))
* **converse:** structured outputs at the prediction level (enforce text.format on /v1/converse) ([6ce29db](https://github.com/DatagridAI/datagrid-python/commit/6ce29dbf32ef8e50451db0d6c0768955e0e96adc))
* **datagrid-ai:** expose beta magpie-3.0 on public Converse API ([3a67279](https://github.com/DatagridAI/datagrid-python/commit/3a672792f5137dab0073111404d08f665c74b921))
* **datagrid-api:** add GET /v1/models listing converse agent models and LLMs ([afb5fc4](https://github.com/DatagridAI/datagrid-python/commit/afb5fc4876c2ec0bded53f6ce835d1520f3c7f3e))
* **datagrid-api:** add model family to GET /v1/models ([13f5a2d](https://github.com/DatagridAI/datagrid-python/commit/13f5a2db867f7bbd59e7d1063dc6c279fbdc7b2b))
* **datagrid-api:** expose agent automations on public API [DGAAI-587] ([379e276](https://github.com/DatagridAI/datagrid-python/commit/379e27612d4ee23d0c727d397717d431fbbdc17b))
* **datagrid-api:** expose agent event-triggers in the public API ([691b9f9](https://github.com/DatagridAI/datagrid-python/commit/691b9f9171db667fb6fbb37a6e6611970953d08d))
* **datagrid-api:** expose knowledge summaries on public API ([ea1e34e](https://github.com/DatagridAI/datagrid-python/commit/ea1e34eea1d28966b069b709680ac2a86df6a98e))
* **event-triggers:** add Egnyte as an agent event-trigger source ([c3698ca](https://github.com/DatagridAI/datagrid-python/commit/c3698ca4fa19209b78d6bbaf136b1f5757df4a69))
* **event-triggers:** add SharePoint Graph provider and enrich client ([7da67a5](https://github.com/DatagridAI/datagrid-python/commit/7da67a57953a7f40ac716396decbdcb4bbad7b59))
* **FAI-390:** structured recort fields for citation ([7fcbff6](https://github.com/DatagridAI/datagrid-python/commit/7fcbff67a2e798d5354c0c3eb3d58c2292a39425))
* **FAI-391:** item-type for citation ([0e2afc8](https://github.com/DatagridAI/datagrid-python/commit/0e2afc8f77a75c70a35f18b95532298b13cb7a24))
* failsafe when font is not available ([#26269](https://github.com/DatagridAI/datagrid-python/issues/26269)) ([#26271](https://github.com/DatagridAI/datagrid-python/issues/26271)) ([4bbff6d](https://github.com/DatagridAI/datagrid-python/commit/4bbff6db7f31fb0320cf4bf388da6fdae3c5127e))
* **mcp-oauth:** persist redirectUri on pending flow and reject callback mismatch ([fc5d97f](https://github.com/DatagridAI/datagrid-python/commit/fc5d97ff7a48b4c3621c148bca063a5d442e1d1b))
* **mcp:** add public Datagrid API MCP OAuth endpoints ([8d2636a](https://github.com/DatagridAI/datagrid-python/commit/8d2636af3b09b13125c2616c7941bb66cc112d9a))
* **observability:** capture the stack of a wedged agent-api-server event loop ([#26115](https://github.com/DatagridAI/datagrid-python/issues/26115)) ([#26347](https://github.com/DatagridAI/datagrid-python/issues/26347)) ([f37ebfe](https://github.com/DatagridAI/datagrid-python/commit/f37ebfe458325c07d02d07cf47625c5dd722e28f))
* **PAIO-37:** add one-off procore_file_id_kind backfill task ([#30996](https://github.com/DatagridAI/datagrid-python/issues/30996)) ([93a61fb](https://github.com/DatagridAI/datagrid-python/commit/93a61fbf5f59ebee22de119b44b99dd5e64b3eeb))
* public Skills generate (DGAAI-860) ([6c2063a](https://github.com/DatagridAI/datagrid-python/commit/6c2063abd773acbfeb80b2717ca7140b1a85549a))
* **server:** page authoring places knowledge images by reference, plus media evals ([1e69947](https://github.com/DatagridAI/datagrid-python/commit/1e69947e19113b0f4477d66be624d4ab0bb01ea0))
* **skills:** Public Skills API (DGAAI-857 + DGAAI-858) ([7e109f5](https://github.com/DatagridAI/datagrid-python/commit/7e109f573c1e1926df76f28fd54ce4c1732372fd))
* **voice:** follow-up delegation with persisted turns and action review ([8bbbb96](https://github.com/DatagridAI/datagrid-python/commit/8bbbb965c1d42efb70f4d9f3a0bf536033a96ca0))
* **voice:** publish turn_index on live transcript and citation events ([c00049d](https://github.com/DatagridAI/datagrid-python/commit/c00049d14120c9e958b619eced08bc5e33d00568))
* **voice:** task cancellation via voice and Inbox API ([d785be2](https://github.com/DatagridAI/datagrid-python/commit/d785be27ba2a76592a3020a35aaf245997b9341c))
* **voice:** tie tool calls to the turn they started in ([0c08f04](https://github.com/DatagridAI/datagrid-python/commit/0c08f0437b7932f04d3ef7c0f7c8e48f1b94f17b))


### Bug Fixes

* **agents:** stop resolving tenant knowledge on GET /v1/agents ([e16c314](https://github.com/DatagridAI/datagrid-python/commit/e16c3141787a61bf876a759295ab24a5ca49bf96))
* **ai:** drop resourceTouch from fallback empty-response check ([#27047](https://github.com/DatagridAI/datagrid-python/issues/27047)) ([e7c374a](https://github.com/DatagridAI/datagrid-python/commit/e7c374a7e1052f9e3e001f7e0b4b1b389ae44402))
* **ai:** steer Magpie 3.0 to Procore Enterprise tools before 360 Reporting ([#30558](https://github.com/DatagridAI/datagrid-python/issues/30558)) ([32875d8](https://github.com/DatagridAI/datagrid-python/commit/32875d8dad449b78f2aff7fdc0a9004aa6174a0e))
* **ai:** use enterprise procore tools for mcp templates ([#27647](https://github.com/DatagridAI/datagrid-python/issues/27647)) ([bfbeacd](https://github.com/DatagridAI/datagrid-python/commit/bfbeacd483b5ca1728af76e96b6f626cef5147ba))
* **api:** expose Gemini 3.8 Flash and remove rollout flag ([6726720](https://github.com/DatagridAI/datagrid-python/commit/6726720cd3a82976d31d7c44ae7f73f852997277))
* **converse:** deliver the final response before the final DB patch ([#27820](https://github.com/DatagridAI/datagrid-python/issues/27820)) ([37d1b27](https://github.com/DatagridAI/datagrid-python/commit/37d1b276bf01ed07ef15620f41075ebd0eac74c7))
* **DGDC-1324:** Fix issue root categories and add timestamps ([#30458](https://github.com/DatagridAI/datagrid-python/issues/30458)) ([d0861f1](https://github.com/DatagridAI/datagrid-python/commit/d0861f1ee4681277d7172ac1dbd9d4b16abf6c48))
* **DGDC-1407:** stop infinite spinner on import config for private credentials ([#30499](https://github.com/DatagridAI/datagrid-python/issues/30499)) ([d1276fe](https://github.com/DatagridAI/datagrid-python/commit/d1276fe8accb611036aa85998c44989b8604b1f2))
* **DGDC-1412:** stop ingest.run.completed Sentry noise, surface configure-task failures ([#30614](https://github.com/DatagridAI/datagrid-python/issues/30614)) ([b68dd47](https://github.com/DatagridAI/datagrid-python/commit/b68dd475dd121646cf29ec582f09626d4568f2f7))
* **DGDC-16:** Fix to avoid droppig agent traces ([#27462](https://github.com/DatagridAI/datagrid-python/issues/27462)) ([b161727](https://github.com/DatagridAI/datagrid-python/commit/b161727c93549fd6386e01e7bbcfa0a5102f8031))
* **DGDC-808:** Fix ACC issue limit blob decode ([#27550](https://github.com/DatagridAI/datagrid-python/issues/27550)) ([888f2bc](https://github.com/DatagridAI/datagrid-python/commit/888f2bc1037fb569e6fc6448798b4f68d7b0a694))
* **FAI-673:** error code ([5d11ec6](https://github.com/DatagridAI/datagrid-python/commit/5d11ec62d628af50fc20ef350b2dbd70b4039076))
* **knowledge:** return "ready" once all rows reach a terminal state (persistent failures no longer hang evals) ([7251a42](https://github.com/DatagridAI/datagrid-python/commit/7251a42c4d84409f0d339ed76afad0771e3de630))
* **magpie-3-0:** unwrap Procore MCP call_tool results and outline spilled JSON ([#28700](https://github.com/DatagridAI/datagrid-python/issues/28700)) ([f342bc9](https://github.com/DatagridAI/datagrid-python/commit/f342bc9efd3cc75b740684d50dcc4ca09b9e47dd))
* **magpie-3-0:** unwrap Procore MCP call_tool results and outline spilled JSON ([#28700](https://github.com/DatagridAI/datagrid-python/issues/28700)) ([28d8454](https://github.com/DatagridAI/datagrid-python/commit/28d8454a41a6ea2061522a212bd3aa88f79c85b1))
* make AddAffectsCreditBalanceToLedger migration idempotent ([#26148](https://github.com/DatagridAI/datagrid-python/issues/26148)) ([#26153](https://github.com/DatagridAI/datagrid-python/issues/26153)) ([6fc25ae](https://github.com/DatagridAI/datagrid-python/commit/6fc25ae7821a57c49e5474e0b2974e07082cb5fe))
* migrate Contract Review Agent calibration ([#30026](https://github.com/DatagridAI/datagrid-python/issues/30026)) ([6e697bc](https://github.com/DatagridAI/datagrid-python/commit/6e697bce8e93007b7a2399d1b22854060809a5b5))


### Performance Improvements

* **copilot:** assemble tenant knowledge without scanning every table ([e7e2cef](https://github.com/DatagridAI/datagrid-python/commit/e7e2cef5935528abbcca49913ead26e3172823c7))


### Chores

* merge production main into the release ([c97e517](https://github.com/DatagridAI/datagrid-python/commit/c97e517158f9c496f67977cde6cba92e5381775a))


### Documentation

* **api-keys:** update API key docs for teamspace access and retire the service-key script ([ce7d23f](https://github.com/DatagridAI/datagrid-python/commit/ce7d23f68cc4ca46e66dfa7edaae15e651254ab3))


### Refactors

* **event-triggers:** consolidate provider-contract and triggerSource enablement groundwork ([da53eb9](https://github.com/DatagridAI/datagrid-python/commit/da53eb958711a4b28d941eff07557604921de9be))
* **shared-ai-types,graph-editor,server,infra:** derive model lists from the registry and delete the hand-maintained arrays (DGAI-972, DGAI-973) ([f6b324b](https://github.com/DatagridAI/datagrid-python/commit/f6b324bbd1ba0f50c12d4d2930025feb00608b86))

## 0.16.0 (2026-06-15)

Full Changelog: [v0.15.0...v0.16.0](https://github.com/DatagridAI/datagrid-python/compare/v0.15.0...v0.16.0)

### Features

* **api:** api update ([86be378](https://github.com/DatagridAI/datagrid-python/commit/86be378925494b8545ff5e36f2b9946d3dec012a))

## 0.15.0 (2026-06-12)

Full Changelog: [v0.14.0...v0.15.0](https://github.com/DatagridAI/datagrid-python/compare/v0.14.0...v0.15.0)

### Features

* **api:** api update ([c11639b](https://github.com/DatagridAI/datagrid-python/commit/c11639be0edcfbf91aada1700ca0dd05459e55e8))
* **api:** api update ([4d3ae73](https://github.com/DatagridAI/datagrid-python/commit/4d3ae73f7f4b3e8c19b9f81ba8f4a20bb2a499ab))
* **api:** api update ([a7e0d55](https://github.com/DatagridAI/datagrid-python/commit/a7e0d5550f33b4f94f3a5e164c884d8fc86128d6))

## 0.14.0 (2026-06-11)

Full Changelog: [v0.13.0...v0.14.0](https://github.com/DatagridAI/datagrid-python/compare/v0.13.0...v0.14.0)

### Features

* **api:** api update ([fe2b15f](https://github.com/DatagridAI/datagrid-python/commit/fe2b15faff280a2cca2d932d117856412109fccf))

## 0.13.0 (2026-06-05)

Full Changelog: [v0.12.0...v0.13.0](https://github.com/DatagridAI/datagrid-python/compare/v0.12.0...v0.13.0)

### Features

* **api:** api update ([5ab61fb](https://github.com/DatagridAI/datagrid-python/commit/5ab61fbf1154cf3af011ad8e51b3d9d443a54b32))

## 0.12.0 (2026-06-04)

Full Changelog: [v0.11.1...v0.12.0](https://github.com/DatagridAI/datagrid-python/compare/v0.11.1...v0.12.0)

### Features

* **api:** api update ([0d0fa4e](https://github.com/DatagridAI/datagrid-python/commit/0d0fa4e7ccfccf4b02066039677ac8d38ff7ae01))
* **api:** api update ([1eb3444](https://github.com/DatagridAI/datagrid-python/commit/1eb3444b253ee8ba40212dce2241944fe81a2a55))
* **api:** api update ([78a6246](https://github.com/DatagridAI/datagrid-python/commit/78a6246e2777d54cf053ca5067dbaf9c1f97ae7b))
* **api:** api update ([5150524](https://github.com/DatagridAI/datagrid-python/commit/5150524b9f7b649cf1c8d001039b8ac1a00a86d2))
* **api:** api update ([8acada1](https://github.com/DatagridAI/datagrid-python/commit/8acada170fee282d93dc329c9b938f018512d7ef))
* **api:** api update ([434714f](https://github.com/DatagridAI/datagrid-python/commit/434714f3b487971b5043b81852805891fad32554))
* **internal/types:** support eagerly validating pydantic iterators ([3ee8d60](https://github.com/DatagridAI/datagrid-python/commit/3ee8d60fbe4d3d25939e725d7ceda779f010efb5))
* support setting headers via env ([c5079b3](https://github.com/DatagridAI/datagrid-python/commit/c5079b3bfe4202920500cb29f1884106ed9b8642))


### Bug Fixes

* **client:** add missing f-string prefix in file type error message ([841bcc5](https://github.com/DatagridAI/datagrid-python/commit/841bcc5f47425ce3cb01e9f00baf32d1faae2553))
* **client:** align converse overload signatures with implementation ([098c2ec](https://github.com/DatagridAI/datagrid-python/commit/098c2ecc9d09ddf339c3db5fa2d74c75839af1a3))
* use correct field name format for multipart file arrays ([5657fbc](https://github.com/DatagridAI/datagrid-python/commit/5657fbcd161da2f88db73c1c9a681264c3b5fc07))


### Performance Improvements

* **client:** optimize file structure copying in multipart requests ([491cdc2](https://github.com/DatagridAI/datagrid-python/commit/491cdc2819ef77864d8c8325acd95a21b3b1d0d4))


### Chores

* **internal:** more robust bootstrap script ([f203172](https://github.com/DatagridAI/datagrid-python/commit/f2031721de803b560f3d704b51b00377789cc5b9))
* **internal:** reformat pyproject.toml ([6b3e401](https://github.com/DatagridAI/datagrid-python/commit/6b3e401de4e6207832f26b064d47ccf221481103))
* **tests:** bump steady to v0.22.1 ([d6e475c](https://github.com/DatagridAI/datagrid-python/commit/d6e475c42a99fd33f098765af810176d14245176))

## 0.11.1 (2026-04-10)

Full Changelog: [v0.11.0...v0.11.1](https://github.com/DatagridAI/datagrid-python/compare/v0.11.0...v0.11.1)

### Bug Fixes

* ensure file data are only sent as 1 parameter ([7eaca40](https://github.com/DatagridAI/datagrid-python/commit/7eaca40439a1bb068f727521caffe8fdc597cb47))

## 0.11.0 (2026-04-09)

Full Changelog: [v0.10.0...v0.11.0](https://github.com/DatagridAI/datagrid-python/compare/v0.10.0...v0.11.0)

### Features

* **api:** api update ([0aaaabb](https://github.com/DatagridAI/datagrid-python/commit/0aaaabb4fe6686df8b3835a8585e3de9c84071ad))


### Bug Fixes

* **client:** preserve hardcoded query params when merging with user params ([870593f](https://github.com/DatagridAI/datagrid-python/commit/870593fcb8e651d3c17cb1679d646a510550dfc4))

## 0.10.0 (2026-04-03)

Full Changelog: [v0.9.0...v0.10.0](https://github.com/DatagridAI/datagrid-python/compare/v0.9.0...v0.10.0)

### Features

* **api:** api update ([accf698](https://github.com/DatagridAI/datagrid-python/commit/accf69874b1d8a2066566883860fffdf94582371))

## 0.9.0 (2026-04-02)

Full Changelog: [v0.8.0...v0.9.0](https://github.com/DatagridAI/datagrid-python/compare/v0.8.0...v0.9.0)

### Features

* **api:** api update ([eb5fa76](https://github.com/DatagridAI/datagrid-python/commit/eb5fa76a5a411febbd36b6c2794b85a7ba658303))
* **api:** api update ([b8cb24c](https://github.com/DatagridAI/datagrid-python/commit/b8cb24cfe234c09173b4c80934c912502d040e30))
* **api:** api update ([992d400](https://github.com/DatagridAI/datagrid-python/commit/992d400b06024768d0210e3096291534d1cec9b1))
* **api:** api update ([1fc54a6](https://github.com/DatagridAI/datagrid-python/commit/1fc54a6f8fbc28d65119d2f13d3186f713dab512))
* **api:** api update ([222dfc1](https://github.com/DatagridAI/datagrid-python/commit/222dfc14087f45206ae9a78f60e6007906d704ff))
* **client:** add custom JSON encoder for extended type support ([f207dcf](https://github.com/DatagridAI/datagrid-python/commit/f207dcff31e4b85f591c6b80e7e34b787a1c73fb))
* **internal:** implement indices array format for query and form serialization ([41a363f](https://github.com/DatagridAI/datagrid-python/commit/41a363fc6ee506472b4d08bf5815fedf8a703df4))


### Bug Fixes

* **client:** add current_view_content and include_steps to all converse() overloads ([6ef5eb6](https://github.com/DatagridAI/datagrid-python/commit/6ef5eb6a48e98e0bd09085df5360678c39f4c265))
* **deps:** bump minimum typing-extensions version ([9433c1e](https://github.com/DatagridAI/datagrid-python/commit/9433c1e1fc2fcf09488b458dc9e775d502cd1786))
* **pydantic:** do not pass `by_alias` unless set ([9a2b381](https://github.com/DatagridAI/datagrid-python/commit/9a2b38130635927bdee97a958109f562c955cbe7))
* sanitize endpoint path params ([5233b1d](https://github.com/DatagridAI/datagrid-python/commit/5233b1d664f935ec66601479a44c1bd4065f4205))


### Chores

* **ci:** skip lint on metadata-only changes ([d97c3bb](https://github.com/DatagridAI/datagrid-python/commit/d97c3bbab2c003b557200e340d471d3461a2c3c9))
* **ci:** skip uploading artifacts on stainless-internal branches ([8145a95](https://github.com/DatagridAI/datagrid-python/commit/8145a95068000b33b83897d37b12e06485698031))
* **ci:** upgrade `actions/github-script` ([e66afb6](https://github.com/DatagridAI/datagrid-python/commit/e66afb6302030aee731b2ece55713b7740b13ac8))
* format all `api.md` files ([c9b690d](https://github.com/DatagridAI/datagrid-python/commit/c9b690d80f2353a0919ba535879bd20151cf7033))
* **internal:** add request options to SSE classes ([37ea7b1](https://github.com/DatagridAI/datagrid-python/commit/37ea7b14ebfb6b3b442a02d1a0ffcf1a1545325d))
* **internal:** bump dependencies ([7e7b89b](https://github.com/DatagridAI/datagrid-python/commit/7e7b89b3a37f678275c0a40ac56eaf8c610ded04))
* **internal:** fix lint error on Python 3.14 ([39da152](https://github.com/DatagridAI/datagrid-python/commit/39da152767201473cdeb78a3c4886aec1a440847))
* **internal:** make `test_proxy_environment_variables` more resilient ([dccf020](https://github.com/DatagridAI/datagrid-python/commit/dccf02049ed4284fff713a5a12de31f2d726ac83))
* **internal:** make `test_proxy_environment_variables` more resilient to env ([c450803](https://github.com/DatagridAI/datagrid-python/commit/c450803e928b90b898afcb4c2c79daeabb32555a))
* **internal:** tweak CI branches ([5e7b789](https://github.com/DatagridAI/datagrid-python/commit/5e7b789af3b2288d2246f2fd090b7d738e9cac13))
* **internal:** update gitignore ([6722208](https://github.com/DatagridAI/datagrid-python/commit/6722208949743e42958a4058540b804a3876898c))
* **test:** do not count install time for mock server timeout ([9b40932](https://github.com/DatagridAI/datagrid-python/commit/9b40932215d0d2dbe5f66451725eb1f74c3c89af))
* **tests:** bump steady to v0.19.4 ([e02f7c8](https://github.com/DatagridAI/datagrid-python/commit/e02f7c8b882f5ea980314b1c4e5292c4ccb58e7b))
* **tests:** bump steady to v0.19.5 ([bacb67d](https://github.com/DatagridAI/datagrid-python/commit/bacb67d2478a7ef3e8b917aae0fabbb07c9c4777))
* **tests:** bump steady to v0.19.6 ([dd452bc](https://github.com/DatagridAI/datagrid-python/commit/dd452bce0fbd26cf773313fbcbf8cff4893d35ef))
* **tests:** bump steady to v0.19.7 ([494add0](https://github.com/DatagridAI/datagrid-python/commit/494add0dbb38fa895d8fcd4d0072497fa9eb3c1a))
* **tests:** bump steady to v0.20.1 ([477d601](https://github.com/DatagridAI/datagrid-python/commit/477d601235fd06d7876d3daaed9c3d629600ebc5))
* **tests:** bump steady to v0.20.2 ([a23f2e7](https://github.com/DatagridAI/datagrid-python/commit/a23f2e7a1d975faf4bae1db571e4a5fd25864d00))
* update mock server docs ([0809100](https://github.com/DatagridAI/datagrid-python/commit/080910019166705973ecc6130801ad52f377ba2e))
* update placeholder string ([4bc6fac](https://github.com/DatagridAI/datagrid-python/commit/4bc6fac561242a05526452ef037115a180c9d112))


### Refactors

* **tests:** switch from prism to steady ([f7ef1e3](https://github.com/DatagridAI/datagrid-python/commit/f7ef1e38f3db66257262b1e2e4bfca4305a6cc65))

## 0.8.0 (2026-01-20)

Full Changelog: [v0.7.0...v0.8.0](https://github.com/DatagridAI/datagrid-python/compare/v0.7.0...v0.8.0)

### Features

* **api:** api update ([5a34b0a](https://github.com/DatagridAI/datagrid-python/commit/5a34b0afc26293e3c3d65a359d15a5708c03c714))


### Chores

* **internal:** update `actions/checkout` version ([789d9fe](https://github.com/DatagridAI/datagrid-python/commit/789d9febde7a4c522ccbaf4b0667208c955acfd1))

## 0.7.0 (2026-01-14)

Full Changelog: [v0.6.0...v0.7.0](https://github.com/DatagridAI/datagrid-python/compare/v0.6.0...v0.7.0)

### Features

* **client:** add support for binary request streaming ([da73956](https://github.com/DatagridAI/datagrid-python/commit/da73956b8ac20f9a97a6c653ec9936181a133466))

## 0.6.0 (2026-01-12)

Full Changelog: [v0.5.1...v0.6.0](https://github.com/DatagridAI/datagrid-python/compare/v0.5.1...v0.6.0)

### Features

* **api:** api update ([280eedb](https://github.com/DatagridAI/datagrid-python/commit/280eedb31fd91fbd4311c6c9afb69113c082205d))

## 0.5.1 (2026-01-07)

Full Changelog: [v0.5.0...v0.5.1](https://github.com/DatagridAI/datagrid-python/compare/v0.5.0...v0.5.1)

### Bug Fixes

* add missing user parameter to sync converse signature ([cba1d21](https://github.com/DatagridAI/datagrid-python/commit/cba1d216dd7e8150d72cea5349dd62887609f8fb))

## 0.5.0 (2026-01-04)

Full Changelog: [v0.4.0...v0.5.0](https://github.com/DatagridAI/datagrid-python/compare/v0.4.0...v0.5.0)

### Features

* **api:** api update ([81f4827](https://github.com/DatagridAI/datagrid-python/commit/81f4827898b4da9b9f181c16f25e273d8a6479f8))


### Chores

* **internal:** add `--fix` argument to lint script ([ab1f498](https://github.com/DatagridAI/datagrid-python/commit/ab1f498ef915e2d056e82d3253989aff8930012e))
* speedup initial import ([50e1fb9](https://github.com/DatagridAI/datagrid-python/commit/50e1fb97929db6825381a3247aa1d514cad3bfed))

## 0.4.0 (2025-12-16)

Full Changelog: [v0.3.0...v0.4.0](https://github.com/DatagridAI/datagrid-python/compare/v0.3.0...v0.4.0)

### Features

* **api:** api update ([c1f41a6](https://github.com/DatagridAI/datagrid-python/commit/c1f41a63c849bc603bfeff4db15f24cef64c5c34))
* **api:** api update ([cc28e60](https://github.com/DatagridAI/datagrid-python/commit/cc28e60c3fe0be5862463008d8dc2c38daae9e20))


### Bug Fixes

* ensure streams are always closed ([32ac012](https://github.com/DatagridAI/datagrid-python/commit/32ac0121c0fab91cd59f3a688633910c245b7758))
* **types:** allow pyright to infer TypedDict types within SequenceNotStr ([997476f](https://github.com/DatagridAI/datagrid-python/commit/997476f77e754e3d91960b2252164e05569bc1e4))


### Chores

* add missing docstrings ([2b5cc82](https://github.com/DatagridAI/datagrid-python/commit/2b5cc82deb6ce5fb992c756933674da53c8d0ad7))
* add Python 3.14 classifier and testing ([640200d](https://github.com/DatagridAI/datagrid-python/commit/640200d010e3d96238699dcffc1d4999cf47174a))
* **deps:** mypy 1.18.1 has a regression, pin to 1.17 ([c6f5782](https://github.com/DatagridAI/datagrid-python/commit/c6f5782b32645dc41a06731572175ecbf2f545bf))
* **docs:** use environment variables for authentication in code snippets ([6edcba1](https://github.com/DatagridAI/datagrid-python/commit/6edcba1fe872dfe00bb0417a8ad9dbe385fc06c9))
* **internal:** add missing files argument to base client ([2e6d189](https://github.com/DatagridAI/datagrid-python/commit/2e6d189f8d3323fc6e63c93dc02d5bf18ffbb224))
* update lockfile ([484feab](https://github.com/DatagridAI/datagrid-python/commit/484feabff028d85ff9bff739889400f31041876f))

## 0.3.0 (2025-11-16)

Full Changelog: [v0.2.0...v0.3.0](https://github.com/DatagridAI/datagrid-python/compare/v0.2.0...v0.3.0)

### Features

* **api:** api update ([e8c0f44](https://github.com/DatagridAI/datagrid-python/commit/e8c0f44805ce05b4b05399b31705b7fbbf1d7538))
* **api:** api update ([c2bf822](https://github.com/DatagridAI/datagrid-python/commit/c2bf822f7a7cf11b42c57b5108357f7bfaf8830c))


### Bug Fixes

* compat with Python 3.14 ([1c2d09f](https://github.com/DatagridAI/datagrid-python/commit/1c2d09f61941976a53b2e7091a7d124eabb353a9))
* **compat:** update signatures of `model_dump` and `model_dump_json` for Pydantic v1 ([2e9c86d](https://github.com/DatagridAI/datagrid-python/commit/2e9c86d4e86695be6450a51ec57fe713642dc8df))


### Chores

* **package:** drop Python 3.8 support ([bd5e411](https://github.com/DatagridAI/datagrid-python/commit/bd5e41114551933f8ae047e439882bdee52f7a25))

## 0.2.0 (2025-11-05)

Full Changelog: [v0.1.0...v0.2.0](https://github.com/DatagridAI/datagrid-python/compare/v0.1.0...v0.2.0)

### Features

* **api:** api update ([6ede68b](https://github.com/DatagridAI/datagrid-python/commit/6ede68b81e37cad531ac631709abece0ce0872fd))
* **api:** api update ([7c8be49](https://github.com/DatagridAI/datagrid-python/commit/7c8be49b0fec7052b0c06af1ab6bb9da999ef12f))
* **api:** api update ([e4a06d0](https://github.com/DatagridAI/datagrid-python/commit/e4a06d0f883234bb14673b0a53bdd6b3bacf07a1))
* improve future compat with pydantic v3 ([cdb8dd9](https://github.com/DatagridAI/datagrid-python/commit/cdb8dd9167fa01929a2af154d55ff6f8df425629))
* **types:** replace List[str] with SequenceNotStr in params ([15d4934](https://github.com/DatagridAI/datagrid-python/commit/15d49343220460e26b870937b05b631cf4600248))


### Bug Fixes

* **client:** close streams without requiring full consumption ([e75dde0](https://github.com/DatagridAI/datagrid-python/commit/e75dde007f1d908ba0aa5c3d18d65d69e21e47fc))


### Chores

* bump `httpx-aiohttp` version to 0.1.9 ([7b03a3b](https://github.com/DatagridAI/datagrid-python/commit/7b03a3bc0679e1f6062c7763729c0bf42fbd8d92))
* do not install brew dependencies in ./scripts/bootstrap by default ([94702df](https://github.com/DatagridAI/datagrid-python/commit/94702dfb2ab0cc048b264db739953ee6a97ec50d))
* **internal/tests:** avoid race condition with implicit client cleanup ([5fb1464](https://github.com/DatagridAI/datagrid-python/commit/5fb14647bc6b6f623f5836196c07da938eac165a))
* **internal:** add Sequence related utils ([8cb0b1a](https://github.com/DatagridAI/datagrid-python/commit/8cb0b1ae289a108827152b7109f707db708811d6))
* **internal:** codegen related update ([9ef1787](https://github.com/DatagridAI/datagrid-python/commit/9ef1787bdae68916408f6b5ce8c65c6198340d2b))
* **internal:** detect missing future annotations with ruff ([309dc5f](https://github.com/DatagridAI/datagrid-python/commit/309dc5f688058139cbc98c2cd303f39b586d2613))
* **internal:** grammar fix (it's -&gt; its) ([2064aa5](https://github.com/DatagridAI/datagrid-python/commit/2064aa5c75b47733e332b9945596517694b7fde9))
* **internal:** move mypy configurations to `pyproject.toml` file ([6c3f2e0](https://github.com/DatagridAI/datagrid-python/commit/6c3f2e03e30fd6fbd9bf8f8c7e3fc7f4c32aad80))
* **internal:** update pydantic dependency ([2e9ee91](https://github.com/DatagridAI/datagrid-python/commit/2e9ee91860ef9dc17df3d632d882f81af33f674f))
* **types:** change optional parameter type from NotGiven to Omit ([85128e9](https://github.com/DatagridAI/datagrid-python/commit/85128e9158c663f120ff853935a238cfe909fcb4))

## 0.1.0 (2025-08-29)

Full Changelog: [v0.1.0-alpha.20...v0.1.0](https://github.com/DatagridAI/datagrid-python/compare/v0.1.0-alpha.20...v0.1.0)

### Features

* **api:** api update ([9830c85](https://github.com/DatagridAI/datagrid-python/commit/9830c85d05913c0899d49a8a6c0fd44ae0948ef9))
* **api:** api update ([81db996](https://github.com/DatagridAI/datagrid-python/commit/81db996156d4bc8bd5783ee341de7d2bee808b4e))
* **api:** api update ([1985dde](https://github.com/DatagridAI/datagrid-python/commit/1985dde9bb3b50bc2fdc88fb0f56835240be5734))
* **api:** api update ([48c997c](https://github.com/DatagridAI/datagrid-python/commit/48c997c3cd8dd16cf6c950661a6ea2d5890ee13f))
* **api:** manual updates ([6a44a7e](https://github.com/DatagridAI/datagrid-python/commit/6a44a7e1018e9f853a3b8e333c8ec4a7da4a8427))


### Bug Fixes

* avoid newer type syntax ([5021142](https://github.com/DatagridAI/datagrid-python/commit/502114289f2cc7e297a48a4d614152e3db2507e4))


### Chores

* **internal:** change ci workflow machines ([c4ae7e9](https://github.com/DatagridAI/datagrid-python/commit/c4ae7e9a443a9418472b28be67fe463c31f13c7d))
* **internal:** update comment in script ([9883ad4](https://github.com/DatagridAI/datagrid-python/commit/9883ad402d2051934ca94a89dccfa0f449c2b58e))
* **internal:** update pyright exclude list ([8d826f0](https://github.com/DatagridAI/datagrid-python/commit/8d826f0081c04b4fba88f8085f4b6623600e70e4))
* update @stainless-api/prism-cli to v5.15.0 ([02a5780](https://github.com/DatagridAI/datagrid-python/commit/02a578058bc73d6fa93c4b594d7b2697a5721550))
* update github action ([7c53335](https://github.com/DatagridAI/datagrid-python/commit/7c5333514d05ca6c79c2aa84046df4b2259e0314))

## 0.1.0-alpha.20 (2025-08-07)

Full Changelog: [v0.1.0-alpha.19...v0.1.0-alpha.20](https://github.com/DatagridAI/datagrid-python/compare/v0.1.0-alpha.19...v0.1.0-alpha.20)

### Features

* **api:** api update ([33ddca7](https://github.com/DatagridAI/datagrid-python/commit/33ddca772837690319df4eec8f5a027289af9bee))
* **api:** api update ([25445ab](https://github.com/DatagridAI/datagrid-python/commit/25445abfb5869678aac3e472cd100b2f7d6a0d27))
* **client:** support file upload requests ([2b878ed](https://github.com/DatagridAI/datagrid-python/commit/2b878edede1dc1c6b61274a23e093d3590a72755))


### Chores

* **internal:** fix ruff target version ([3319eb8](https://github.com/DatagridAI/datagrid-python/commit/3319eb8c073d1153da2532e62444e1a711b80dd4))
* **project:** add settings file for vscode ([d03aa0a](https://github.com/DatagridAI/datagrid-python/commit/d03aa0a5e13ec7bce2197d469f5e414622891e2f))

## 0.1.0-alpha.19 (2025-07-23)

Full Changelog: [v0.1.0-alpha.18...v0.1.0-alpha.19](https://github.com/DatagridAI/datagrid-python/compare/v0.1.0-alpha.18...v0.1.0-alpha.19)

### Bug Fixes

* **parsing:** parse extra field types ([556dd44](https://github.com/DatagridAI/datagrid-python/commit/556dd44012acef8e2e3aec3e2f389d5561047d29))

## 0.1.0-alpha.18 (2025-07-22)

Full Changelog: [v0.1.0-alpha.17...v0.1.0-alpha.18](https://github.com/DatagridAI/datagrid-python/compare/v0.1.0-alpha.17...v0.1.0-alpha.18)

### Features

* clean up environment call outs ([7cc9b31](https://github.com/DatagridAI/datagrid-python/commit/7cc9b315a597741958907b334dc0022652e42730))


### Bug Fixes

* **parsing:** ignore empty metadata ([f5884fb](https://github.com/DatagridAI/datagrid-python/commit/f5884fbd1b60bb73ec9908893c2332751dcb4828))

## 0.1.0-alpha.17 (2025-07-12)

Full Changelog: [v0.1.0-alpha.16...v0.1.0-alpha.17](https://github.com/DatagridAI/datagrid-python/compare/v0.1.0-alpha.16...v0.1.0-alpha.17)

### Bug Fixes

* **client:** don't send Content-Type header on GET requests ([4732ccc](https://github.com/DatagridAI/datagrid-python/commit/4732cccf189fa83ec1c1838e32288b341fb508e5))


### Chores

* **readme:** fix version rendering on pypi ([83e8f48](https://github.com/DatagridAI/datagrid-python/commit/83e8f48587fad3c4fb81522632502046bc688273))

## 0.1.0-alpha.16 (2025-07-10)

Full Changelog: [v0.1.0-alpha.15...v0.1.0-alpha.16](https://github.com/DatagridAI/datagrid-python/compare/v0.1.0-alpha.15...v0.1.0-alpha.16)

### Bug Fixes

* **parsing:** correctly handle nested discriminated unions ([8db4008](https://github.com/DatagridAI/datagrid-python/commit/8db400826d2c272fa9ac3aef1c42e7bb07884882))


### Chores

* **internal:** bump pinned h11 dep ([f658efc](https://github.com/DatagridAI/datagrid-python/commit/f658efc24fb9a2df8b4e2a4acf0fd768c72020d4))
* **package:** mark python 3.13 as supported ([bf4ec47](https://github.com/DatagridAI/datagrid-python/commit/bf4ec471f9ec2bfeb64f632eda4693a4fc8de54c))

## 0.1.0-alpha.15 (2025-07-04)

Full Changelog: [v0.1.0-alpha.14...v0.1.0-alpha.15](https://github.com/DatagridAI/datagrid-python/compare/v0.1.0-alpha.14...v0.1.0-alpha.15)

### Features

* **api:** api update ([811c9b8](https://github.com/DatagridAI/datagrid-python/commit/811c9b81e94b6bf5704a78ef4a832cc09b5e0751))


### Chores

* **ci:** change upload type ([4e2f02c](https://github.com/DatagridAI/datagrid-python/commit/4e2f02cae19e106f00e5df1d232a12f023ea3266))

## 0.1.0-alpha.14 (2025-06-30)

Full Changelog: [v0.1.0-alpha.13...v0.1.0-alpha.14](https://github.com/DatagridAI/datagrid-python/compare/v0.1.0-alpha.13...v0.1.0-alpha.14)

### Bug Fixes

* **ci:** correct conditional ([6f8ff47](https://github.com/DatagridAI/datagrid-python/commit/6f8ff471850a13b1f708202e62447ac229516cca))


### Chores

* **ci:** only run for pushes and fork pull requests ([7f3dac3](https://github.com/DatagridAI/datagrid-python/commit/7f3dac3e1210be75377890c3f7ede8094fbc497b))

## 0.1.0-alpha.13 (2025-06-27)

Full Changelog: [v0.1.0-alpha.12...v0.1.0-alpha.13](https://github.com/DatagridAI/datagrid-python/compare/v0.1.0-alpha.12...v0.1.0-alpha.13)

### Bug Fixes

* **ci:** release-doctor — report correct token name ([e3db8d6](https://github.com/DatagridAI/datagrid-python/commit/e3db8d60a1de6a9bc0078b072a241268538e2f61))


### Chores

* **tests:** skip some failing tests on the latest python versions ([ab78ea3](https://github.com/DatagridAI/datagrid-python/commit/ab78ea360c718461a625214638325d145e58ee15))

## 0.1.0-alpha.12 (2025-06-23)

Full Changelog: [v0.1.0-alpha.11...v0.1.0-alpha.12](https://github.com/DatagridAI/datagrid-python/compare/v0.1.0-alpha.11...v0.1.0-alpha.12)

### Features

* **api:** api update ([97b7538](https://github.com/DatagridAI/datagrid-python/commit/97b753863e3a06eb7d5a6423ac389b5a1d75ad52))
* **client:** add support for aiohttp ([b304bb4](https://github.com/DatagridAI/datagrid-python/commit/b304bb47e44d39bd29d8d5d322cd552ae2b2f8b9))


### Documentation

* **client:** fix httpx.Timeout documentation reference ([d51d6cd](https://github.com/DatagridAI/datagrid-python/commit/d51d6cd68237bc2f88670d509b986684b6a3d6ce))

## 0.1.0-alpha.11 (2025-06-18)

Full Changelog: [v0.1.0-alpha.10...v0.1.0-alpha.11](https://github.com/DatagridAI/datagrid-python/compare/v0.1.0-alpha.10...v0.1.0-alpha.11)

### Bug Fixes

* **tests:** fix: tests which call HTTP endpoints directly with the example parameters ([4dd9a53](https://github.com/DatagridAI/datagrid-python/commit/4dd9a53b654967f9e5d9ee6f84cd80dcf4b9734a))


### Chores

* **ci:** enable for pull requests ([a07a3c0](https://github.com/DatagridAI/datagrid-python/commit/a07a3c0f1ad7869f4078687e9f19b8d597458fdf))
* **internal:** update conftest.py ([962a1ac](https://github.com/DatagridAI/datagrid-python/commit/962a1acdaba134e06cc4370fed0fd85aa22b4313))
* **readme:** update badges ([e63d5b8](https://github.com/DatagridAI/datagrid-python/commit/e63d5b8b4538f0a1fcd71b31862a6f60f47de359))
* **tests:** add tests for httpx client instantiation & proxies ([1e7b9e8](https://github.com/DatagridAI/datagrid-python/commit/1e7b9e81bcbe864b60541a1d5e42df41e7d8d370))

## 0.1.0-alpha.10 (2025-06-13)

Full Changelog: [v0.1.0-alpha.9...v0.1.0-alpha.10](https://github.com/DatagridAI/datagrid-python/compare/v0.1.0-alpha.9...v0.1.0-alpha.10)

### Features

* **client:** add follow_redirects request option ([5c794ae](https://github.com/DatagridAI/datagrid-python/commit/5c794ae0ed92b3669a5fcb0d5884cea3f96cbb1b))


### Bug Fixes

* **client:** correctly parse binary response | stream ([03be065](https://github.com/DatagridAI/datagrid-python/commit/03be065c4e07a8cc7def153f131b80d872aef7e8))


### Chores

* **docs:** remove reference to rye shell ([ef6eee4](https://github.com/DatagridAI/datagrid-python/commit/ef6eee4fc57446563961f69590d717d207b82760))
* **docs:** remove unnecessary param examples ([f09ed5e](https://github.com/DatagridAI/datagrid-python/commit/f09ed5ec8c93c8e74ef11ec561eefc706ea60954))
* **tests:** run tests in parallel ([a4d5067](https://github.com/DatagridAI/datagrid-python/commit/a4d506709f15ac43062baaf759ef6333a5b16648))

## 0.1.0-alpha.9 (2025-06-01)

Full Changelog: [v0.1.0-alpha.8...v0.1.0-alpha.9](https://github.com/DatagridAI/datagrid-python/compare/v0.1.0-alpha.8...v0.1.0-alpha.9)

### Features

* **api:** api update ([0ad7592](https://github.com/DatagridAI/datagrid-python/commit/0ad7592206a7e680e8aafdc1b6c9bc881a7c4c5e))
* **api:** api update ([f034485](https://github.com/DatagridAI/datagrid-python/commit/f034485d95f21eec4d13f4fd7f220264e1f37318))

## 0.1.0-alpha.8 (2025-05-26)

Full Changelog: [v0.1.0-alpha.7...v0.1.0-alpha.8](https://github.com/DatagridAI/datagrid-python/compare/v0.1.0-alpha.7...v0.1.0-alpha.8)

### Features

* **api:** api update ([aea656c](https://github.com/DatagridAI/datagrid-python/commit/aea656c2ab600a852c00a334f613e98206d554e6))
* **api:** api update ([1389cc2](https://github.com/DatagridAI/datagrid-python/commit/1389cc212729fa13bb70bbe3b8090235d8a6f789))
* **api:** api update ([2fba8c9](https://github.com/DatagridAI/datagrid-python/commit/2fba8c901ccd767d60970e9cabb10d5d427354b9))
* **api:** api update ([9e42c13](https://github.com/DatagridAI/datagrid-python/commit/9e42c13e25ba478b40dcceeca93c668a4589730d))
* **api:** api update ([2cfc00c](https://github.com/DatagridAI/datagrid-python/commit/2cfc00cce15bb7ea89af7290c020799cef1738ed))
* **api:** api update ([3f7a4b6](https://github.com/DatagridAI/datagrid-python/commit/3f7a4b6f54df771231c0dbe607b3245f63c5f375))
* **api:** api update ([2eced62](https://github.com/DatagridAI/datagrid-python/commit/2eced625be77bfaa14acd5ebd3abe16060a61dc1))


### Bug Fixes

* **package:** support direct resource imports ([6aa3ba4](https://github.com/DatagridAI/datagrid-python/commit/6aa3ba4ab0790575ad5711c6e929939a58a19a1b))
* **package:** support direct resource imports ([79ab574](https://github.com/DatagridAI/datagrid-python/commit/79ab574c90bcd5c3b3d04980e1ce5afe48a5393d))
* **perf:** optimize some hot paths ([a69daa1](https://github.com/DatagridAI/datagrid-python/commit/a69daa1c5169ff72bc537df7b18c4c50152e7286))
* **perf:** skip traversing types for NotGiven values ([414feb0](https://github.com/DatagridAI/datagrid-python/commit/414feb0c31bc502bc3546582053069f933c3f85f))
* **pydantic v1:** more robust ModelField.annotation check ([146f01d](https://github.com/DatagridAI/datagrid-python/commit/146f01d0e7169be367ca05028168460ccf612069))


### Chores

* broadly detect json family of content-type headers ([8a68411](https://github.com/DatagridAI/datagrid-python/commit/8a684111c8d66787c5daee7893e1ba81ab545be3))
* **ci:** add timeout thresholds for CI jobs ([1457fc3](https://github.com/DatagridAI/datagrid-python/commit/1457fc387d89dc9eb9e7cf66d0c636aae74bf079))
* **ci:** fix installation instructions ([fa43889](https://github.com/DatagridAI/datagrid-python/commit/fa4388974b31ae164cc7f8a79f70547e3cf9baee))
* **ci:** fix installation instructions ([519082b](https://github.com/DatagridAI/datagrid-python/commit/519082b94778805c818e44644356d7b3994e8518))
* **ci:** only use depot for staging repos ([7ed9b36](https://github.com/DatagridAI/datagrid-python/commit/7ed9b36be8b24b7cbb2acf98f974d49335ce16b9))
* **ci:** upload sdks to package manager ([237bec1](https://github.com/DatagridAI/datagrid-python/commit/237bec1db34fa84cc91e9fbe4d262850ae4f4ec8))
* **ci:** upload sdks to package manager ([c7f7994](https://github.com/DatagridAI/datagrid-python/commit/c7f7994d05bb2c09f9e23860d67d47bf5582fde8))
* **client:** minor internal fixes ([bb6292d](https://github.com/DatagridAI/datagrid-python/commit/bb6292d31ff45618bd588933e236f01fbf729fac))
* **docs:** grammar improvements ([6dda73b](https://github.com/DatagridAI/datagrid-python/commit/6dda73bca8237e5bbe40501ce4ea4dd2c6a6a18f))
* **docs:** grammar improvements ([e3e01f1](https://github.com/DatagridAI/datagrid-python/commit/e3e01f1a3df3a966ec9ddf7b003055b88545bdb2))
* **internal:** avoid errors for isinstance checks on proxies ([e3c5849](https://github.com/DatagridAI/datagrid-python/commit/e3c5849536afd935133809262975c357acffb538))
* **internal:** avoid errors for isinstance checks on proxies ([8466e9d](https://github.com/DatagridAI/datagrid-python/commit/8466e9d00af69df60fe3195560545620b917d0ad))
* **internal:** base client updates ([74039a9](https://github.com/DatagridAI/datagrid-python/commit/74039a90bac677cdb4ecd9ff41167c9055660cf8))
* **internal:** bump pyright version ([77d0e04](https://github.com/DatagridAI/datagrid-python/commit/77d0e0418254c204eab6fb854d488ccf3fb02d7b))
* **internal:** codegen related update ([fbc4788](https://github.com/DatagridAI/datagrid-python/commit/fbc4788e7c796fa8fb6d44cd29c8f4a68b66e2da))
* **internal:** codegen related update ([8119d34](https://github.com/DatagridAI/datagrid-python/commit/8119d347b0f334c56d94c3787a9c05b9b77f28dd))
* **internal:** codegen related update ([e4a139c](https://github.com/DatagridAI/datagrid-python/commit/e4a139cfe2d534b6006022e48e0c845012097640))
* **internal:** expand CI branch coverage ([7d209af](https://github.com/DatagridAI/datagrid-python/commit/7d209af6c136f63d93bdcd96a7fd29a2240b1160))
* **internal:** fix list file params ([c4351ad](https://github.com/DatagridAI/datagrid-python/commit/c4351adc26a005c36216aa69474f4f2383d76207))
* **internal:** import reformatting ([752a0a6](https://github.com/DatagridAI/datagrid-python/commit/752a0a66d0f870d9b72a02ab132230ef8188ec12))
* **internal:** reduce CI branch coverage ([57d7ee4](https://github.com/DatagridAI/datagrid-python/commit/57d7ee431da0fb6f254326aec135091afae89056))
* **internal:** refactor retries to not use recursion ([bfc18e5](https://github.com/DatagridAI/datagrid-python/commit/bfc18e59a26e61857c5d6f3ea46aec4c4f352550))
* **internal:** remove trailing character ([03603f3](https://github.com/DatagridAI/datagrid-python/commit/03603f38fe84988f4c65b0719ccd5592a85bc59b))
* **internal:** slight transform perf improvement ([a52f0ef](https://github.com/DatagridAI/datagrid-python/commit/a52f0ef31f266fe06c159f6016cb6776a02450bd))
* **internal:** update file param examples ([19ce6f7](https://github.com/DatagridAI/datagrid-python/commit/19ce6f71a86377b5f2bc9f9715ea99ca82fb705e))
* **internal:** update models test ([971e32a](https://github.com/DatagridAI/datagrid-python/commit/971e32a83a6c989f09c73b9762af93a43241c9f1))
* **internal:** update pyright settings ([eb4dae9](https://github.com/DatagridAI/datagrid-python/commit/eb4dae9b15bc335d0c0fde519500daa7e5159e11))
* **internal:** version bump ([#24](https://github.com/DatagridAI/datagrid-python/issues/24)) ([f850000](https://github.com/DatagridAI/datagrid-python/commit/f850000c03228166a29845fc18b6b4e2b2c6c9d3))
* update SDK settings ([b4bfae6](https://github.com/DatagridAI/datagrid-python/commit/b4bfae697b07d2ff8fcab69a5c843ec07903cdab))
* update SDK settings ([5af1a58](https://github.com/DatagridAI/datagrid-python/commit/5af1a584341a893357a148e3cccf1d462542e53b))
* update SDK settings ([37733b7](https://github.com/DatagridAI/datagrid-python/commit/37733b7c7d83ab1a717406fafeb2af742d248a0a))
* update SDK settings ([db8780d](https://github.com/DatagridAI/datagrid-python/commit/db8780d77cf39f92deec8a00e83c4c5215c2d400))
* update SDK settings ([6851c91](https://github.com/DatagridAI/datagrid-python/commit/6851c91ff6cca9b42d8d9b7dc6039cd626cedfb5))

## 0.1.0-alpha.7 (2025-04-03)

Full Changelog: [v0.1.0-alpha.6...v0.1.0-alpha.7](https://github.com/DatagridAI/datagrid-python/compare/v0.1.0-alpha.6...v0.1.0-alpha.7)

### Features

* **api:** api update ([6024f2c](https://github.com/DatagridAI/datagrid-python/commit/6024f2c26df9aefde5cc396f0ac76daee22e555c))
* **api:** api update ([9f8986d](https://github.com/DatagridAI/datagrid-python/commit/9f8986d7f2537250fa02e53ecbdcada4750db896))
* **api:** api update ([ec3c727](https://github.com/DatagridAI/datagrid-python/commit/ec3c727b772116faea0d64d9f72eee4727af49a8))
* **api:** api update ([366491b](https://github.com/DatagridAI/datagrid-python/commit/366491b88ccdb9d698faa7d19f530561992e775c))
* **api:** api update ([fdd0edf](https://github.com/DatagridAI/datagrid-python/commit/fdd0edf3ec67058a347d4b47d1f6c657c50b86e1))


### Bug Fixes

* **ci:** ensure pip is always available ([7333b0f](https://github.com/DatagridAI/datagrid-python/commit/7333b0fb136954b1f490fc51c42b3598d3bbc284))
* **ci:** remove publishing patch ([23fbdd8](https://github.com/DatagridAI/datagrid-python/commit/23fbdd82d9fbe918c8ef28d9a437eb2a21061899))
* **types:** handle more discriminated union shapes ([60b6945](https://github.com/DatagridAI/datagrid-python/commit/60b694538e89756badf3bc1eb5e45c2a86f312bb))


### Chores

* fix typos ([6d417a0](https://github.com/DatagridAI/datagrid-python/commit/6d417a0466ca5ce33f653c1114af4e18e19669e4))
* go live ([9b4fbf1](https://github.com/DatagridAI/datagrid-python/commit/9b4fbf195e38ceaab87ed93ffd086f9cfd8750ef))
* go live ([938c836](https://github.com/DatagridAI/datagrid-python/commit/938c836827490764e550b2fd2c42874125f0e514))
* go live ([#17](https://github.com/DatagridAI/datagrid-python/issues/17)) ([2c038ba](https://github.com/DatagridAI/datagrid-python/commit/2c038baf6e09ebd2c65630c242895b5bb585ccb7))
* go live ([#19](https://github.com/DatagridAI/datagrid-python/issues/19)) ([dfbc3ca](https://github.com/DatagridAI/datagrid-python/commit/dfbc3cae6a6602b39172c77d90dba5515e2e7e2b))
* **internal:** bump rye to 0.44.0 ([56f5b6e](https://github.com/DatagridAI/datagrid-python/commit/56f5b6efcc404937c2a2d586967709e147933cd5))
* **internal:** codegen related update ([9e57466](https://github.com/DatagridAI/datagrid-python/commit/9e57466158d9e16926d5edcb5c53054708631d60))
* **internal:** remove extra empty newlines ([b54de0b](https://github.com/DatagridAI/datagrid-python/commit/b54de0ba993ad58222df632eca3c8a754cd55efa))
* update SDK settings ([22cc8c2](https://github.com/DatagridAI/datagrid-python/commit/22cc8c239a282a07d2fdc2ef40f25e976ac8989a))
* update SDK settings ([#20](https://github.com/DatagridAI/datagrid-python/issues/20)) ([78e7524](https://github.com/DatagridAI/datagrid-python/commit/78e7524024c5c2b79b17d5d34338a8ae4b2ad179))


### Documentation

* revise readme docs about nested params ([868768f](https://github.com/DatagridAI/datagrid-python/commit/868768f89aa8aa8f169496404050b8a76aee397d))

## 0.1.0-alpha.6 (2025-04-03)

Full Changelog: [v0.1.0-alpha.5...v0.1.0-alpha.6](https://github.com/DatagridAI/datagrid-python/compare/v0.1.0-alpha.5...v0.1.0-alpha.6)

### Features

* **api:** api update ([1d75da9](https://github.com/DatagridAI/datagrid-python/commit/1d75da98c63d3280a3e03c76121d2fe6b07ce12f))
* **api:** api update ([60a4ca6](https://github.com/DatagridAI/datagrid-python/commit/60a4ca686fe70137e2bd7e2366fffc1823c6f49b))
* **api:** api update ([52939fd](https://github.com/DatagridAI/datagrid-python/commit/52939fdb8b703414efc1568bec0659ef23548d80))
* **api:** api update ([fb19d73](https://github.com/DatagridAI/datagrid-python/commit/fb19d73af6dcf03941d3866351c581f2cff2a5b4))
* **api:** api update ([93fb0d4](https://github.com/DatagridAI/datagrid-python/commit/93fb0d4e4e1dc6e5172429515e70aad79e0ad6e2))
* **api:** api update ([941cf45](https://github.com/DatagridAI/datagrid-python/commit/941cf4546e4878e8489756c98c2570c98f570f6c))
* **api:** api update ([66b6770](https://github.com/DatagridAI/datagrid-python/commit/66b6770bdde6d3a77ed50613b25fcb1fb33220d4))
* **api:** api update ([b5d6a8c](https://github.com/DatagridAI/datagrid-python/commit/b5d6a8ca109ee89ad067c52bc2a9742e77e438b8))
* **api:** manual updates ([97e0bd5](https://github.com/DatagridAI/datagrid-python/commit/97e0bd582eb2428bd0abd8423e8c90995b0654f8))
* **api:** manual updates ([2b17522](https://github.com/DatagridAI/datagrid-python/commit/2b17522f5b743047bba597447667fbdcd302fdf4))
* **api:** update via SDK Studio ([9b8b99d](https://github.com/DatagridAI/datagrid-python/commit/9b8b99de5655c824bba0cd1c39ebe86d111e7fda))
* **api:** update via SDK Studio ([4356f22](https://github.com/DatagridAI/datagrid-python/commit/4356f2273f8df43faa7e72caf384a717aeb11283))
* **client:** allow passing `NotGiven` for body ([80af128](https://github.com/DatagridAI/datagrid-python/commit/80af12839a681c57ffe197630d8909812d72aeec))
* **client:** send `X-Stainless-Read-Timeout` header ([9be674c](https://github.com/DatagridAI/datagrid-python/commit/9be674c4ae28023120412482e57f860622067800))
* sse converse ([d771e3b](https://github.com/DatagridAI/datagrid-python/commit/d771e3bbcbc2cf0be4f368d0d1ab56a523b88c81))
* sse converse ([d771e3b](https://github.com/DatagridAI/datagrid-python/commit/d771e3bbcbc2cf0be4f368d0d1ab56a523b88c81))
* support for SSE converse ([0e95ca4](https://github.com/DatagridAI/datagrid-python/commit/0e95ca428a7593a13a7be1f47256aef30ff9b3e9))


### Bug Fixes

* asyncify on non-asyncio runtimes ([18b81e5](https://github.com/DatagridAI/datagrid-python/commit/18b81e5b94d50c9ac1d221be9f960c719ea53fcf))
* **client:** mark some request bodies as optional ([80af128](https://github.com/DatagridAI/datagrid-python/commit/80af12839a681c57ffe197630d8909812d72aeec))
* **client:** only call .close() when needed ([49224f5](https://github.com/DatagridAI/datagrid-python/commit/49224f551ffa1cf522b8f915c0150f6b0ccec8b3))
* correctly handle deserialising `cls` fields ([4e06990](https://github.com/DatagridAI/datagrid-python/commit/4e06990be5b8fb76cad39b97dafb0a7b350c45f8))
* proper header ([710309f](https://github.com/DatagridAI/datagrid-python/commit/710309ffd9ed01d181d5d44368454d63c6285a7a))
* rm docstring from the overloaded def ([75b11ce](https://github.com/DatagridAI/datagrid-python/commit/75b11ceac6c49277ca3e0f51b9648d061077793c))
* tests ([94160e8](https://github.com/DatagridAI/datagrid-python/commit/94160e8dac5014ea368517637ad7180b0ed514f2))


### Chores

* **docs:** update client docstring ([cf00c67](https://github.com/DatagridAI/datagrid-python/commit/cf00c6780a611b64a4e6c275e1bf4090f7b8b04f))
* go live ([#1](https://github.com/DatagridAI/datagrid-python/issues/1)) ([b608c44](https://github.com/DatagridAI/datagrid-python/commit/b608c44014061206cd2a0b2023fd6fe715107bfb))
* go live ([#1](https://github.com/DatagridAI/datagrid-python/issues/1)) ([379ce7a](https://github.com/DatagridAI/datagrid-python/commit/379ce7a02b84a30151f647b86ff1ba94d6f1d695))
* go live ([#10](https://github.com/DatagridAI/datagrid-python/issues/10)) ([18e8a01](https://github.com/DatagridAI/datagrid-python/commit/18e8a0151ea1afa7724c82923cbde1639ecdd960))
* go live ([#12](https://github.com/DatagridAI/datagrid-python/issues/12)) ([2e31e51](https://github.com/DatagridAI/datagrid-python/commit/2e31e5110cb8a84952ded99e6a380a6cb7059b96))
* go live ([#14](https://github.com/DatagridAI/datagrid-python/issues/14)) ([377e546](https://github.com/DatagridAI/datagrid-python/commit/377e546829b09b4bae97dd31870639943577defb))
* go live ([#3](https://github.com/DatagridAI/datagrid-python/issues/3)) ([31dd324](https://github.com/DatagridAI/datagrid-python/commit/31dd324ceb90b1c9a7d546ed984bee88c5dbc1ca))
* go live ([#6](https://github.com/DatagridAI/datagrid-python/issues/6)) ([75ac964](https://github.com/DatagridAI/datagrid-python/commit/75ac96490178d1214d15741c9a12e2e3868b6703))
* **internal:** bummp ruff dependency ([f4eefdf](https://github.com/DatagridAI/datagrid-python/commit/f4eefdf62acaa67e3cdd64d7e9ae516ddf176546))
* **internal:** bump httpx dependency ([413952c](https://github.com/DatagridAI/datagrid-python/commit/413952c264538f97d317c95d87876cb058d64c8d))
* **internal:** change default timeout to an int ([359c23c](https://github.com/DatagridAI/datagrid-python/commit/359c23c3276a032c7ead84d44f61ead0ec22dd0d))
* **internal:** codegen related update ([3cd8e1a](https://github.com/DatagridAI/datagrid-python/commit/3cd8e1afe81e4c438b663a1022677045fa052cd8))
* **internal:** codegen related update ([b38e485](https://github.com/DatagridAI/datagrid-python/commit/b38e48539cf573deb543c5a4b3e1c9a001494c6b))
* **internal:** codegen related update ([8e61214](https://github.com/DatagridAI/datagrid-python/commit/8e61214d9e0c146005e00bf1dfdd3563af952acd))
* **internal:** codegen related update ([a2a5915](https://github.com/DatagridAI/datagrid-python/commit/a2a5915b64fc7c52da27ffb39f95d63e7b39e69c))
* **internal:** codegen related update ([e44f3ba](https://github.com/DatagridAI/datagrid-python/commit/e44f3ba933e4c22292f33126ffd804e7459c4331))
* **internal:** codegen related update ([31f7bfd](https://github.com/DatagridAI/datagrid-python/commit/31f7bfdeabb11f65d7c4c6548475b1a856147c11))
* **internal:** codegen related update ([6597ed4](https://github.com/DatagridAI/datagrid-python/commit/6597ed414dcb7e2a1bd03163f3bf26fa7d0ba27f))
* **internal:** fix devcontainers setup ([dce524c](https://github.com/DatagridAI/datagrid-python/commit/dce524c041c77b024e633443ba9e5acbc06b847b))
* **internal:** fix some typos ([d7bf113](https://github.com/DatagridAI/datagrid-python/commit/d7bf11367981380729d2eee052e0bcd5bc2c5837))
* **internal:** fix type traversing dictionary params ([1d381eb](https://github.com/DatagridAI/datagrid-python/commit/1d381ebfed07d84c9763ae80af19aa31ed39a35e))
* **internal:** minor formatting changes ([1608034](https://github.com/DatagridAI/datagrid-python/commit/16080345f25c83d34a2fbd2250741f061aedae6c))
* **internal:** minor type handling changes ([bd2ae66](https://github.com/DatagridAI/datagrid-python/commit/bd2ae6666eae680c0c26f05a91a7d6476541fb33))
* **internal:** properly set __pydantic_private__ ([e4b9ec6](https://github.com/DatagridAI/datagrid-python/commit/e4b9ec680aab049141b55110bc88bc22e8ee94cc))
* **internal:** remove unused http client options forwarding ([dadae7c](https://github.com/DatagridAI/datagrid-python/commit/dadae7c7cf6949c504bcdcb1fddb14945b1211b3))
* **internal:** update client tests ([08398a7](https://github.com/DatagridAI/datagrid-python/commit/08398a7439cc156a16a84d2e044864476fd05824))
* sync repo ([8397cc3](https://github.com/DatagridAI/datagrid-python/commit/8397cc34de7a7ba2ced88732507070148bd7921c))
* update SDK settings ([#3](https://github.com/DatagridAI/datagrid-python/issues/3)) ([dd5ded3](https://github.com/DatagridAI/datagrid-python/commit/dd5ded35ca67baa02693285fcde3f5ac85d8feee))
* update SDK settings ([#4](https://github.com/DatagridAI/datagrid-python/issues/4)) ([acd7f70](https://github.com/DatagridAI/datagrid-python/commit/acd7f70e749b1c9dad7df54fe1a1b64f4d42ffe8))
* update SDK settings ([#8](https://github.com/DatagridAI/datagrid-python/issues/8)) ([7370457](https://github.com/DatagridAI/datagrid-python/commit/7370457e992a180d2ea42d8499402e30b6d774b2))


### Documentation

* fix typos ([647dc35](https://github.com/DatagridAI/datagrid-python/commit/647dc35d4c22fcf7964b5df9e512b6213c6ed71b))
* **readme:** example snippet for client context manager ([34d4dc9](https://github.com/DatagridAI/datagrid-python/commit/34d4dc9bf14f6d6aef814c7055a415873bc3aef5))
* update URLs from stainlessapi.com to stainless.com ([85a7345](https://github.com/DatagridAI/datagrid-python/commit/85a73452c81fc9186bc48c1916f46f31a890ed04))

## 0.1.0-alpha.5 (2025-03-05)

Full Changelog: [v0.1.0-alpha.4...v0.1.0-alpha.5](https://github.com/DatagridAI/datagrid-python/compare/v0.1.0-alpha.4...v0.1.0-alpha.5)

### Features

* **api:** api update ([1d75da9](https://github.com/DatagridAI/datagrid-python/commit/1d75da98c63d3280a3e03c76121d2fe6b07ce12f))
* **api:** api update ([60a4ca6](https://github.com/DatagridAI/datagrid-python/commit/60a4ca686fe70137e2bd7e2366fffc1823c6f49b))
* **api:** api update ([52939fd](https://github.com/DatagridAI/datagrid-python/commit/52939fdb8b703414efc1568bec0659ef23548d80))
* **client:** allow passing `NotGiven` for body ([80af128](https://github.com/DatagridAI/datagrid-python/commit/80af12839a681c57ffe197630d8909812d72aeec))
* **client:** send `X-Stainless-Read-Timeout` header ([9be674c](https://github.com/DatagridAI/datagrid-python/commit/9be674c4ae28023120412482e57f860622067800))


### Bug Fixes

* asyncify on non-asyncio runtimes ([18b81e5](https://github.com/DatagridAI/datagrid-python/commit/18b81e5b94d50c9ac1d221be9f960c719ea53fcf))
* **client:** mark some request bodies as optional ([80af128](https://github.com/DatagridAI/datagrid-python/commit/80af12839a681c57ffe197630d8909812d72aeec))


### Chores

* **docs:** update client docstring ([cf00c67](https://github.com/DatagridAI/datagrid-python/commit/cf00c6780a611b64a4e6c275e1bf4090f7b8b04f))
* go live ([#14](https://github.com/DatagridAI/datagrid-python/issues/14)) ([377e546](https://github.com/DatagridAI/datagrid-python/commit/377e546829b09b4bae97dd31870639943577defb))
* **internal:** bummp ruff dependency ([f4eefdf](https://github.com/DatagridAI/datagrid-python/commit/f4eefdf62acaa67e3cdd64d7e9ae516ddf176546))
* **internal:** change default timeout to an int ([359c23c](https://github.com/DatagridAI/datagrid-python/commit/359c23c3276a032c7ead84d44f61ead0ec22dd0d))
* **internal:** fix devcontainers setup ([dce524c](https://github.com/DatagridAI/datagrid-python/commit/dce524c041c77b024e633443ba9e5acbc06b847b))
* **internal:** fix type traversing dictionary params ([1d381eb](https://github.com/DatagridAI/datagrid-python/commit/1d381ebfed07d84c9763ae80af19aa31ed39a35e))
* **internal:** minor type handling changes ([bd2ae66](https://github.com/DatagridAI/datagrid-python/commit/bd2ae6666eae680c0c26f05a91a7d6476541fb33))
* **internal:** properly set __pydantic_private__ ([e4b9ec6](https://github.com/DatagridAI/datagrid-python/commit/e4b9ec680aab049141b55110bc88bc22e8ee94cc))
* **internal:** remove unused http client options forwarding ([dadae7c](https://github.com/DatagridAI/datagrid-python/commit/dadae7c7cf6949c504bcdcb1fddb14945b1211b3))
* **internal:** update client tests ([08398a7](https://github.com/DatagridAI/datagrid-python/commit/08398a7439cc156a16a84d2e044864476fd05824))


### Documentation

* update URLs from stainlessapi.com to stainless.com ([85a7345](https://github.com/DatagridAI/datagrid-python/commit/85a73452c81fc9186bc48c1916f46f31a890ed04))

## 0.1.0-alpha.4 (2025-01-29)

Full Changelog: [v0.1.0-alpha.3...v0.1.0-alpha.4](https://github.com/DatagridAI/datagrid-python/compare/v0.1.0-alpha.3...v0.1.0-alpha.4)

### Features

* **api:** api update ([fb19d73](https://github.com/DatagridAI/datagrid-python/commit/fb19d73af6dcf03941d3866351c581f2cff2a5b4))


### Chores

* go live ([#10](https://github.com/DatagridAI/datagrid-python/issues/10)) ([18e8a01](https://github.com/DatagridAI/datagrid-python/commit/18e8a0151ea1afa7724c82923cbde1639ecdd960))
* go live ([#12](https://github.com/DatagridAI/datagrid-python/issues/12)) ([2e31e51](https://github.com/DatagridAI/datagrid-python/commit/2e31e5110cb8a84952ded99e6a380a6cb7059b96))
* sync repo ([8397cc3](https://github.com/DatagridAI/datagrid-python/commit/8397cc34de7a7ba2ced88732507070148bd7921c))

## 0.1.0-alpha.3 (2025-01-28)

Full Changelog: [v0.1.0-alpha.2...v0.1.0-alpha.3](https://github.com/DatagridAI/datagrid-python/compare/v0.1.0-alpha.2...v0.1.0-alpha.3)

### Chores

* go live ([#6](https://github.com/DatagridAI/datagrid-python/issues/6)) ([75ac964](https://github.com/DatagridAI/datagrid-python/commit/75ac96490178d1214d15741c9a12e2e3868b6703))
* update SDK settings ([#8](https://github.com/DatagridAI/datagrid-python/issues/8)) ([7370457](https://github.com/DatagridAI/datagrid-python/commit/7370457e992a180d2ea42d8499402e30b6d774b2))

## 0.1.0-alpha.2 (2025-01-27)

Full Changelog: [v0.1.0-alpha.1...v0.1.0-alpha.2](https://github.com/DatagridAI/datagrid-python/compare/v0.1.0-alpha.1...v0.1.0-alpha.2)

### Features

* **api:** api update ([93fb0d4](https://github.com/DatagridAI/datagrid-python/commit/93fb0d4e4e1dc6e5172429515e70aad79e0ad6e2))
* **api:** api update ([941cf45](https://github.com/DatagridAI/datagrid-python/commit/941cf4546e4878e8489756c98c2570c98f570f6c))
* **api:** api update ([66b6770](https://github.com/DatagridAI/datagrid-python/commit/66b6770bdde6d3a77ed50613b25fcb1fb33220d4))
* **api:** manual updates ([97e0bd5](https://github.com/DatagridAI/datagrid-python/commit/97e0bd582eb2428bd0abd8423e8c90995b0654f8))
* **api:** manual updates ([2b17522](https://github.com/DatagridAI/datagrid-python/commit/2b17522f5b743047bba597447667fbdcd302fdf4))
* sse converse ([d771e3b](https://github.com/DatagridAI/datagrid-python/commit/d771e3bbcbc2cf0be4f368d0d1ab56a523b88c81))
* sse converse ([d771e3b](https://github.com/DatagridAI/datagrid-python/commit/d771e3bbcbc2cf0be4f368d0d1ab56a523b88c81))
* support for SSE converse ([0e95ca4](https://github.com/DatagridAI/datagrid-python/commit/0e95ca428a7593a13a7be1f47256aef30ff9b3e9))


### Bug Fixes

* proper header ([710309f](https://github.com/DatagridAI/datagrid-python/commit/710309ffd9ed01d181d5d44368454d63c6285a7a))
* rm docstring from the overloaded def ([75b11ce](https://github.com/DatagridAI/datagrid-python/commit/75b11ceac6c49277ca3e0f51b9648d061077793c))
* tests ([94160e8](https://github.com/DatagridAI/datagrid-python/commit/94160e8dac5014ea368517637ad7180b0ed514f2))


### Chores

* go live ([#1](https://github.com/DatagridAI/datagrid-python/issues/1)) ([b608c44](https://github.com/DatagridAI/datagrid-python/commit/b608c44014061206cd2a0b2023fd6fe715107bfb))
* go live ([#3](https://github.com/DatagridAI/datagrid-python/issues/3)) ([31dd324](https://github.com/DatagridAI/datagrid-python/commit/31dd324ceb90b1c9a7d546ed984bee88c5dbc1ca))
* **internal:** codegen related update ([3cd8e1a](https://github.com/DatagridAI/datagrid-python/commit/3cd8e1afe81e4c438b663a1022677045fa052cd8))
* **internal:** minor formatting changes ([1608034](https://github.com/DatagridAI/datagrid-python/commit/16080345f25c83d34a2fbd2250741f061aedae6c))
* update SDK settings ([#4](https://github.com/DatagridAI/datagrid-python/issues/4)) ([acd7f70](https://github.com/DatagridAI/datagrid-python/commit/acd7f70e749b1c9dad7df54fe1a1b64f4d42ffe8))

## 0.1.0-alpha.1 (2025-01-15)

Full Changelog: [v0.0.1-alpha.0...v0.1.0-alpha.1](https://github.com/ToricLabs/datagrid-python/compare/v0.0.1-alpha.0...v0.1.0-alpha.1)

### Features

* **api:** api update ([b5d6a8c](https://github.com/ToricLabs/datagrid-python/commit/b5d6a8ca109ee89ad067c52bc2a9742e77e438b8))
* **api:** update via SDK Studio ([9b8b99d](https://github.com/ToricLabs/datagrid-python/commit/9b8b99de5655c824bba0cd1c39ebe86d111e7fda))
* **api:** update via SDK Studio ([4356f22](https://github.com/ToricLabs/datagrid-python/commit/4356f2273f8df43faa7e72caf384a717aeb11283))


### Bug Fixes

* **client:** only call .close() when needed ([49224f5](https://github.com/ToricLabs/datagrid-python/commit/49224f551ffa1cf522b8f915c0150f6b0ccec8b3))
* correctly handle deserialising `cls` fields ([4e06990](https://github.com/ToricLabs/datagrid-python/commit/4e06990be5b8fb76cad39b97dafb0a7b350c45f8))


### Chores

* go live ([#1](https://github.com/ToricLabs/datagrid-python/issues/1)) ([379ce7a](https://github.com/ToricLabs/datagrid-python/commit/379ce7a02b84a30151f647b86ff1ba94d6f1d695))
* **internal:** bump httpx dependency ([413952c](https://github.com/ToricLabs/datagrid-python/commit/413952c264538f97d317c95d87876cb058d64c8d))
* **internal:** codegen related update ([b38e485](https://github.com/ToricLabs/datagrid-python/commit/b38e48539cf573deb543c5a4b3e1c9a001494c6b))
* **internal:** codegen related update ([8e61214](https://github.com/ToricLabs/datagrid-python/commit/8e61214d9e0c146005e00bf1dfdd3563af952acd))
* **internal:** codegen related update ([a2a5915](https://github.com/ToricLabs/datagrid-python/commit/a2a5915b64fc7c52da27ffb39f95d63e7b39e69c))
* **internal:** codegen related update ([e44f3ba](https://github.com/ToricLabs/datagrid-python/commit/e44f3ba933e4c22292f33126ffd804e7459c4331))
* **internal:** codegen related update ([31f7bfd](https://github.com/ToricLabs/datagrid-python/commit/31f7bfdeabb11f65d7c4c6548475b1a856147c11))
* **internal:** codegen related update ([6597ed4](https://github.com/ToricLabs/datagrid-python/commit/6597ed414dcb7e2a1bd03163f3bf26fa7d0ba27f))
* **internal:** fix some typos ([d7bf113](https://github.com/ToricLabs/datagrid-python/commit/d7bf11367981380729d2eee052e0bcd5bc2c5837))
* update SDK settings ([#3](https://github.com/ToricLabs/datagrid-python/issues/3)) ([dd5ded3](https://github.com/ToricLabs/datagrid-python/commit/dd5ded35ca67baa02693285fcde3f5ac85d8feee))


### Documentation

* fix typos ([647dc35](https://github.com/ToricLabs/datagrid-python/commit/647dc35d4c22fcf7964b5df9e512b6213c6ed71b))
* **readme:** example snippet for client context manager ([34d4dc9](https://github.com/ToricLabs/datagrid-python/commit/34d4dc9bf14f6d6aef814c7055a415873bc3aef5))
