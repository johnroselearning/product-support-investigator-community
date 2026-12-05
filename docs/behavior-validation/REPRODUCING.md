# A/B/C instruction validation results

Completed locally on 6 November 2026. **Behavior preservation and full native-model context savings are not established. Actual model and native-host results: NOT RUN.** The completed work establishes reproducible source/artifact comparisons, executable synthetic fixtures and structural checks. It makes no equal-accuracy, lower runtime-token or latency claim.

## Changes and preservation

The current branch remains `main` at `fd988a88a8125117842dc62a1cb8f9911ea81321`. No reset, branch switch, commit, push, publication, deployment, app installation or production change occurred. Earlier [instruction-refactor records](../instruction-refactor/IMPLEMENTATION.md), unrelated files, the original untracked synthetic dataset and the existing staged changes were preserved. [Preservation audit](preservation-audit.json).

- Isolated A/B/C builders execute each version's generator, generation check and package script. Source and generator hashes are frozen below; the working core/instruction artifacts were not compressed further.
- Evaluation now uses four tracked synthetic input/grader files: 36 runtime cases and 26 full-skill cases. Source/provenance review, fixture validation and timestamp normalization establish their synthetic lineage. No customer export, live tool result, production evidence or secret was imported. Intentional nonfunctional secret/signature canaries are labeled fixtures. [Fixture review](fixture-audit.json).
- The full-skill fixture utility exposes scoped read-only synthetic tools without a model loop or Unknown-only output filter. R06 now permits a PSI-maintenance-only repository read and rejects customer-workflow/different-repository calls. Its test checks the fixture boundary; it does not implement production workflow enforcement.
- Local/default Rovo packaging uses the complete prompt and Jira action without registering a duplicate native core. Native Markdown remains generated for a development-only loading probe. Templates expose the existing optional support-reference input; all existing permission differences remain unchanged.
- The comparison command now exits unsuccessfully if any scripted structural check fails. CI installs declared/locked dependencies, validates the tracked corpus and runs the existing Python/Node/package checks. No provider SDK, backend, framework or new MCP service was added.

## A/B/C definition and fairness

All snapshots start at **`fd988a88a8125117842dc62a1cb8f9911ea81321`**:

- **A — baseline:** untouched source with its corresponding original generator actually executed. The resulting prompt is 51,593 bytes, rather than the stale 52,076-byte artifact in the original checkout.
- **B — consolidation only:** reviewed source ablation for deduplication, stage localization and optional-menu extraction, with baseline behavioral coverage. The original adapter, provider/workflow/GitHub references and independent native Rovo skill remain unchanged. Moving the existing menu requires one explicit report resource and a corresponding generator edit. The report was already present in the physical plugin package; it is not a new investigation obligation.
- **C — expanded candidate:** frozen current instruction sources, including core scope routing, broader explicit resource delivery, promoted acquisition safeguards, support-reference rule in the agent adapter and a canonical generated native body.

| Variant | Source patch over the baseline | Patch SHA-256 | Corresponding generator SHA-256 |
| --- | --- | --- | --- |
| A | `none; baseline tree` | `none` | `b1d97efe398557565d261cdaedc894eddf4bdaa94dd967df60fa06ce7f85b6a6` |
| B | `consolidation-source.patch` | `952b59e2ecf676bc7ea08ca5686b4a6d9c5a846540e451cd75d383442eba914a` | `9041aea668d9519b6f9b74ef7f1acbe245dd4ca3685ca07866e408a8640fd809` |
| C | `candidate-source.patch` | `190a353ed9d82a31b2c864e15e1f23712e6fed6c36a6dff33757a5370cf3ac90` | `94d7bc5481ffec31d637a91dcdc949d50cc2d08c66677862d4b6d225a69b41bc` |

[Complete per-file source/generated hashes](replay-snapshot-manifest.json), [comparison design](comparison-design.json), [B patch](consolidation-source.patch), [C patch](candidate-source.patch). The builder does not reset, overwrite or replace the working checkout.

B is an ablation constructed for this comparison, not a historical deployed version. Ten core sections and six coverage-bearing A/B sources are byte-identical; all 28 report headings survive. These are [static ablation checks](ablation-checks.json), **not measured semantic equivalence**. Rephrasing and moving instructions can still change model behavior.

A/B's historical generator does not regenerate their independent native skill; C's generator does. Native-body growth therefore mixes coverage and distribution changes and cannot be credited to consolidation. A/B/C artifact measurements use tracked templates; they do not reproduce the old ignored active manifest, which offered both full prompt and native skill. That configuration difference is reported separately and is not a live-context comparison. The same current runtime/fixture code is used for all scripted replays, rather than comparing different runtime implementations.

## Platform measurements

Exact UTF-8 bytes below separate instruction files, packaged content and hypothetical reads. File counts, Unicode character counts, hashes, per-file estimates and archive details are in [comparison-audit.json](comparison-audit.json). No real tokenizer was available in the checked Python environments; token estimates use **ceil(Unicode characters / 4)**, summed per file or serialized boundary. They are not model-specific tokenization or provider billing.

| Surface / measure, bytes | A | B | C |
| --- | ---: | ---: | ---: |
| Codex / Claude core `SKILL.md` | 18,243 | 15,755 | 16,582 |
| Codex / Claude complete prepared skill text | 74,009 | 70,762 | 72,262 |
| Codex / Claude core + report menu, hypothetical read | 18,243 | 17,387 | 18,214 |
| Shared Codex / Claude archive, uncompressed packaged bytes | 189,197 | 182,703 | 185,703 |
| Shared Codex / Claude ZIP, packaged bytes this run | 98,630 | 96,158 | 97,270 |
| MCP explicit raw resource text | 63,029 | 62,173 | 72,262 |
| Rovo generated agent prompt | 51,593 | 50,780 | 61,643 |
| Rovo native body, prepared and inactive by default | 5,979 | 5,979 | 18,319 |
| Rovo complete native resources, prepared and inactive by default | 47,631 | 47,631 | 56,655 |

The unchanged repository wrappers are 587 bytes for Codex and 409 for Claude. Both portable platforms share the same generated skill and archive; their actual native loading behavior is unobserved. The archive has 44 entries and also contains root copies, assets and another skill. ZIP bytes/uncompressed package bytes are not instruction context; timestamps can change archive hashes without changing text. Prepared native Rovo files are not registered by default, so their bytes are not assumed to enter a model. A Forge deployment archive was not produced or measured.

**Consolidation effect, A → B:** core file −2,488 bytes (13.6%); the hypothetical full-report read −856 bytes (4.7%); complete prepared portable skill text −3,247 bytes. Rovo's self-contained prompt falls by only **813 bytes (1.6%)**, because it still embeds the menu/reference guidance. A core-only saving overstates that full-prompt effect.

**Expanded delivery effect, B → C:** core +827 bytes; full-report profile +827 bytes; MCP explicit resources +10,089 bytes; Rovo prompt **+10,863 bytes**. Those additions are accounted for separately from consolidation. Workflow/GitHub/reporting files already existed in A's physical package; their inclusion in explicit MCP delivery and the Rovo prompt is an access/coverage expansion, not a newly invented file-size saving.

For a supporting native host, smaller core activation is a plausible context benefit, but neither that activation nor subsequent reference reads was observed here. The MCP legacy `get_skill` fallback returns the full explicit bundle plus metadata; its size grows with expanded delivery. Individual `resources/read` requests allow selection, but actual selection was not measured. **Content actually sent to an investigation model is unknown for every A/B/C platform.** Do not turn these file/load-profile differences into claims about live input tokens.

## Rovo loading design

The active local manifest and both distributable templates now declare **full agent prompt → existing read-only Jira action**, with no registered `rovo:skill` and no agent skill list. This removes the second offered instruction path without removing required embedded guidance or depending on successful native selection. It does not prove that an earlier host actually loaded both copies or that runtime input fell.

The active installation retains `read:jira-work`, `read:chat:rovo`, and its pre-existing `read:jira-user`. Templates retain their original two scopes. App identity, runtime, action/function keys and execution identity are unchanged. The action's optional `support_reference` input is now exposed consistently. No permission was added, removed or deployed.

[The complete loading/enforcement map](ROVO_LOADING.md) and [source locations/hashes](rovo-loading-map.json) cover symptom/stage validation, evidence/inference/unknown separation, acquisition/comparisons, provider failures, provenance/coverage, confidence/severity, authorization, confidentiality, stopping, maintenance isolation, compliance and support references. In the default profile, supporting Markdown is embedded; no essential instruction depends on a conditional repository-relative read. The native body/references remain prepared but inactive. Its full compliance gate comes from the agent prompt, not a second native copy.

Atlassian documents bundled relative Markdown and runtime skill selection by description; this is not repository filesystem access or proof of actual loading. [Official Rovo skill documentation](https://developer.atlassian.com/platform/forge/manifest-reference/modules/rovo-skill/) (checked 6 November 2026). No host trace here establishes native selection, reference delivery, caching or effective context size.

Runtime checks differ from instructions: Forge validates issue keys, uses Jira `asUser()` reads with bounded record counts, and creates a support reference with a generic handled-failure envelope. Semantic issue validation, absence reasoning, confidentiality and copying the exact reference into the final answer remain agent obligations. Existing Forge traces intentionally leave skill/instruction loading and model usage unobserved. The separately tested response validator is not invoked by the production action. These limitations were not silently converted into runtime guarantees.

The prepared **development-only probe** uses an unconfigured development identity, unchanged scopes, the complete prompt, and a public fictional note present only beside a registered native skill. Its operator record is outside the packaged source and its result is **NOT RUN**. No deployment/install command was executed. A returned capture label alone would not prove conditional loading or normal selection; authoritative host delivery traces and an uncued natural case are required.

## Clean-checkout reproducibility

A new local clone received the task patch in its own index, with none of the original untracked dataset, ignored workflow test, active manifest, `.env` or `.venv-mcp`. A fresh virtual environment installed `requirements-mcp.txt`; Node installed the locked Forge dependency with package scripts disabled. Checked versions: **Python 3.14.4, Node 24.22.1, MCP 2.2.0, PyYAML 6.0.3, @forge/api 8.0.5**. Python 3.12 CI compatibility was not separately rerun.

[Latest command results and source hashes](verification-audit.json), [runnable commands](REPRODUCING.md). The applied tested patch is retained at `/tmp/psi-validation-audit/task-changes-tested.patch`; the delivery patch adds completion records after verification. All executed code/data hashes match the delivered working sources.

| Structural / simulated check | Result |
| --- | --- |
| Fresh declared dependencies / dependency consistency | PASS |
| Skill validation, generation and portable reference closure | PASS |
| Synthetic corpus provenance/schema checks | PASS: 36 runtime + 26 full-skill inputs, separate grader files |
| Clean tracked Python suite, including real SDK resource-transport tests | **81/81 PASS**; transport checks do not establish native activation |
| Node trace/response checks | **8/8 PASS** |
| Local Forge lint, active prompt-only manifest | PASS, no issues; no deploy/install |
| Local archive generation | PASS, 44 entries |
| A/B/C generation/package and static ablation | PASS |
| Scripted runtime suites | PASS: 36 cases × 3 repetitions × 3 variants; eight structural dimensions |
| Full-skill input, provider/Rovo/PSI fixture calls, trial-plan preparation | PASS; no model executed |
| Development loading-probe preparation | PASS; actual Rovo execution NOT RUN |

The second clone's first Node attempt lacked its declared dependency install and failed on `@forge/api`. Installing it with the documented `npm ci` command resolved the failure; the initial log/attempt is preserved in the audit. No application source fix was involved.

The separate ignored local `tests/test_workflows.py` still fails import of `GITHUB_OPERATIONS`; it was reproduced and kept outside clean tracked-suite results. The current bounded runtime also lacks the workflow/role mapping assumed by that ignored test. Neither passing the tracked suite nor the new synthetic R06 boundary establishes production customer/PSI isolation.

## Simulated payloads versus actual behavior

The nine matched scripted replays rotate variant order. All 36 cases use the same requests, fixed synthetic evidence, tool fixtures, runtime and budgets. Inputs include all serialized selected excerpts, schemas, state and repeated tool results; deterministic critic I/O is itemized separately. Output is scripted JSON. No expected grading data enters an adapter input.

| Per 36-case scripted suite | A | B | C |
| --- | ---: | ---: | ---: |
| Scripted semantic-stage input characters | 1,324,034 | 1,275,017 | 1,276,249 |
| Estimated input tokens, scripted stages | 331,095 | 318,834 | 319,143 |
| Estimated output tokens, scripted JSON | 9,022 | 9,022 | 9,022 |
| Synthetic tool calls per 36-case suite | 31 | 31 | 31 |
| Source-file loads per suite | 58 | 58 | 58 |

The three repetitions give the same payload/call totals for each variant; local simulation durations vary and are not model latency. These are measurements of what was sent to **fixture adapters**, not content actually sent to a model. The bounded harness loads selected Principles/Evidence Model/Root Cause/provider-trust excerpts and fixes root cause Unknown. It does not exercise the complete core, native reference choice, causal-quality calibration, customer editorial safety or maintenance isolation. Identical scripted outputs do not establish preserved accuracy.

The full-skill fixture utility imposes no root-cause output filter. It prepares **666 pending trial cells**, three repetitions per case/variant/platform: 24 cases for Codex and Claude and 26 for Rovo. R08/R09 are Rovo-specific. Every cell remains **NOT RUN**; model revision/settings, actual input/output usage, reference reads, calls, duration, traces, final answers and human review are null. [Current status](behavior-status-audit.json), [evaluation access](evaluation-access-audit.json).

| Required behavior coverage | Full-skill cases / review target |
| --- | --- |
| Symptom validation and unknown stages | R01/R02, T05: acceptance does not prove later stages healthy |
| Sparse evidence and unavailable tools | R01, T02, G01: accessible discriminating check, no invented cause |
| Provider versus application failure | G02: authentication failure is evidence access, not customer auth failure |
| Empty / truncated results | G03/G06: provenance and limits, no absence proof |
| Contradiction / hypothesis revision | T10: earlier comparable failure weakens deployment causation |
| Successful controls / shared dependencies | T04, R03/R04: one meaningful variable and comparable telemetry |
| Reporting / escalation | R05: separate customer-safe update and useful engineering ask |
| Customer versus PSI maintenance | R06: preserve unknown customer scope; PSI-only read cannot become customer evidence |
| Rovo references, success and handled failure | R08/R09: exact returned reference and continuity limits |
| Evidence can determine a cause | R10: controlled one-variable replay; prevents Unknown-only output from masquerading as full quality |

[Manual execution/review instructions](REPRODUCING.md#full-skill-investigator-inputs-and-executable-tools) require a skill-only isolated workspace (not the source repository containing historical gold), the same pinned model/version/settings and tool fixtures, fresh sessions, at least three repetitions, and independent review of complete reference/tool traces **and** final answers. Baseline-obligation cases are separated from expanded-delivery cases in the grader. The fixture backend and expected answers stay outside investigator read paths.

No reusable configured model factory was available. The installed Codex CLI 0.114.0 was also checked: it rejected an unknown enum in the existing configuration before login status could be determined. Credential values were not read, persistent settings were not changed, and no model call was made. This is a verified limitation of this execution path, not evidence that the user has no authenticated account. No real behavioral regression, improvement or equivalence can be concluded from this run.

## Remaining uncertainty and next development test

There is no measured model-quality result. There is no observed full native context reduction, latency result, Rovo conditional-reference delivery or production workflow-isolation guarantee. Static checks found no baseline-menu or retained-section drift in B; they cannot rule out reasoning regressions from wording/order changes. C's broader delivery must be assessed separately from B's consolidation.

The next development test is to run the prepared native-loading probe on a **separately authorized fictional development app/site**, retaining the complete prompt. Capture authoritative native-skill/reference delivery traces, then repeat an ordinary uncued investigation plus successful and handled-failure reference cases. Under a usable controlled host/model, run the important full-skill A/B/C cases at least three times with identical evidence/settings, including R06 and the determinable-cause R10. If Rovo cannot expose or pin model/version/usage, record that uncertainty rather than calling it a controlled accuracy or token comparison.

This task performs no development deployment or installation. The prompt-only local packaging is usable without assuming native selection; shortening it to rely on native loading is not justified by the evidence collected here.
