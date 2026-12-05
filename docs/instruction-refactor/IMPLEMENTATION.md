# Conservative instruction refactor — implementation record

Completed locally on 6 November 2026. Instruction preservation has been reviewed structurally; **actual model-driven behavior remains unverified**. No accuracy or latency improvement is claimed.

## Baseline and scope

- Revision: `fd988a88a8125117842dc62a1cb8f9911ea81321`, branch `main`. The tracked tree started clean. The user's explicit instruction to keep the current branch takes precedence over CONTRIBUTING's routine branch recommendation. No branch switch, reset, restoration, commit, push, publication or deployment was performed.
- No applicable `AGENTS.md` was present in the repository or its parent directories. Read `CONTRIBUTING.md`, generators, adapters, platform manifests, references and existing evaluation code. Applied skill-creator and Atlassian Forge implementation guidance.
- [baseline.json](baseline.json) records exact source hashes/counts, the initial untracked-file list with hashes, and validation results. Those pre-existing files remain unchanged. The ignored active Forge manifest is also unchanged. Ignored local workflow tests and harness dataset were inspected but not altered.
- Earlier `docs/optimization/` notes describe a different compact-core/generator arrangement. The current root still had two comparison sections, the inline menu, an all-Markdown Rovo generator and independent handwritten Rovo skill. This refactor uses the current source and retains existing unique retrieval safeguards; it does not replay the older optimization.
- Baseline validation failed on stale Rovo prompt and trace-contract artifacts. Baseline local discovery ran 74 entries: 69 passed; one stale-bundle error, three MCP initialization timeouts in sandbox isolation, and one import error in the **ignored local** `tests/test_workflows.py`. The existing fixture evaluator passed 36/36 in eight dimensions; both Node test files passed. These are simulations/package checks, not model-quality evidence.

## Decisions

| Opportunity | Decision | Reason |
| --- | --- | --- |
| Successful-path + differential investigation | Applied | One core procedure preserves controls, shared components, one-variable comparison, telemetry comparability, alternative explanations and the useful extra-stage example. |
| A: principles / acquisition / sequence / fallback | Applied selectively | Principles retain obligations; acquisition explains how to get discriminating evidence; workflow preserves sequence; fallback handles limited access. Removed repeated procedure text while keeping a short final quality gate. |
| B: goal / validation / layers / workflow | Applied | One localization section holds symptom validation, surface/stage selection, stage checks and explicit unknown-stage rule. Workflow calls that procedure. API and CLI path examples remain. |
| C: customer communication | Retained inline | The short section carries essential confidentiality and update content; moving it saves little and risks making safety conditional. Extended reporting is optional. |
| C: engineering escalation | Applied narrowly | Triggers and required handoff contents stay core; existing escalation reference supplies the extended template. |
| D: output contract | Applied | Sparse response remains core. Existing reporting reference retains all 28 optional headings; it is now in the explicit installable/MCP bundle. No mandatory generic response headings were introduced. |
| E: vendor examples | Retained unchanged | Useful recognition examples remain vendor-neutral. No token target justified deleting them. Existing GitHub guidance now participates in generation/distribution and has a conditional core route. |
| Customer vs PSI maintenance | Applied as routing/preservation | Existing workflow/GitHub reference rules are now discoverable from core and explicitly bundled. Essential isolation stays core; no harness routing/runtime rewrite. |
| Unique divergent Rovo rules | Preserved | Promoted its retrieval-efficiency section to the canonical provider reference. Promoted exact support-reference behavior to the platform adapter source. Duplicate methodology in old Rovo references is now covered by the generated core. |
| Rovo prompt reduction through conditional references | Deferred | Keep the self-contained prompt for manifest templates without a skill module; package Markdown beside the declared native skill where supported. Native skill selection/loading remains unobserved. |
| Further methodology/provider deduplication | Retained | Specialized acquisition contracts, surface-specific checks, examples, stop conditions and safety constraints serve different purposes. No evidence supports further removal. |
| Runtime/harness restructuring, new services, permissions | Deferred/out of scope | No new backend, orchestration, MCP service, permissions, provider SDK or production behavior is necessary. Existing ignored workflow-test/runtime mismatch is unrelated. |

## Authoritative sources and generated artifacts

- `SKILL.md` is the authoritative investigation core; root `references/` and `COMMUNITY.md` hold supporting guidance. `references/reporting.md` owns the optional report menu. `skill_adapter/bundle.py` explicitly lists every shipped resource, including reporting, workflows and GitHub.
- Codex: `codex/SKILL.md` delegates to `../SKILL.md` in this repository. Portable Codex installs use generated `skills/product-support-investigator/`, whose core is byte-identical to root. `.codex-plugin/plugin.json` points at `./skills/`.
- Claude: unchanged `claude/CLAUDE.md` delegates to root. The Claude plugin archive contains `.claude-plugin/plugin.json` and the same self-contained generated skill directory. Local archive checks resolve references with no repository files available. Native installation/activation in either host has not been exercised.
- Rovo: `atlassian/compliance-gate.txt` remains first in the generated agent prompt. `atlassian/rovo-adapter.txt` supplies Jira/caller-permission and support-reference rules. New `atlassian/rovo-skill-header.txt` preserves existing discovery metadata and action allowlist. `scripts/sync_skill.py` generates both `forge-app/prompts/investigator.md` and `forge-app/skills/product-support-investigation/` from these and the same canonical body/references. It also regenerates `docs/OUTPUT_FORMAT.md` from the reporting reference and trace metadata from the generated bytes in a single pass.
- No generated copies were hand-edited. The generated Rovo reference updates reconcile formerly divergent files with canonical content. Existing Codex/Claude wrappers, manifests, action/function keys, scopes, runtime and execution code remain unchanged.

The existing MCP server supports individual `resources/read` requests. Its legacy `get_skill` fallback still returns the **entire allowlisted bundle**, including optional references and helpers. This refactor adds no selective fallback mode; moving the menu out of core cannot be credited as context savings on that full-bundle path. Native skill files and individual resource reads support the conditional routes.


Atlassian documents bundled Markdown references relative to a declared `rovo:skill` directory and runtime selection by description. It does not grant repository filesystem access; executable skill sources are unsupported. [Official Rovo skill documentation](https://developer.atlassian.com/platform/forge/manifest-reference/modules/rovo-skill/) (checked 6 November 2026).

The ignored local manifest declares this skill and the agent's skill key. The checked-in manifest templates load the prompt without declaring that module. Therefore **the agent prompt still embeds all bundled Markdown**, including the optional report menu and scope safeguards. Reference paths there are source labels. Rovo receives a larger self-contained prompt than the portable core; if a host also selects the native skill, duplicate context is possible. Actual selection, reference reads, caching and total runtime context were not measured. Optional Python helpers remain Codex/Claude resources, never Rovo actions or executable Rovo skill files. Forge lint validates local schema/packaging; it does not prove runtime loading or investigate an installed environment.

## Behavior-preservation map

Before locations refer to the baseline revision above, including then-divergent Rovo references. After locations refer to this working tree. This map is an instruction audit, **not proof that a model follows the instructions**. Unchanged detailed playbooks remain bundled.

| Behavior / safeguard | Before source | After source |
| --- | --- | --- |
| Validate symptom before cause; label unverified/intermittent/historical/resolved states | `SKILL.md:31` | `SKILL.md:30` |
| Goal, failure surface/stage; evidence per stage; unknown stages never healthy | `SKILL.md:49` | `SKILL.md:30` |
| Observed / Inferred / Unknown; direct evidence preferred; no invented evidence, identifiers or tool results | `SKILL.md:12` | `SKILL.md:12` |
| Smallest useful acquisition; relevant available read-only tools before accessible check; capture and branching outcomes; essential clarification | `SKILL.md:74` | `SKILL.md:43` |
| Start with supplied evidence; no vendor/access requirement; explicit insufficient-evidence response and next action | `SKILL.md:287` | `SKILL.md:199` |
| Search narrow-to-broad; avoid repeated non-discriminating searches | `SKILL.md:202` | `SKILL.md:158` |
| Successful control, shared components/differences; compare before broad troubleshooting; retain stage-D example | `SKILL.md:128` | `SKILL.md:93` |
| One meaningful variable; comparable telemetry selectors/expression/environment/resolution preserved | `references/evidence-providers.md:26` | `SKILL.md:93` |
| No shared-dependency blame without explanation of differing outcomes | `SKILL.md:141` | `SKILL.md:99` |
| Re-rank hypotheses on contradiction; historical matches, deployments and correlation are leads; qualitative confidence | `SKILL.md:166` | `SKILL.md:122` |
| Symptom vs immediate failure vs underlying cause vs contributing factors; retain five causal-confidence labels | `SKILL.md:182` | `SKILL.md:138` |
| Provider auth/timeout/rate-limit/query/unavailability are access limitations; not customer failures | `SKILL.md:124` | `SKILL.md:89` |
| Empty/truncated results cannot establish absence; preserve provenance, query scope, source time and coverage | `references/evidence-providers.md:11` | `references/evidence-providers.md:11` |
| Evidence/correlation IDs and reliability; absence useful only with expected signal and sufficient coverage | `SKILL.md:94` | `SKILL.md:59` |
| Severity from demonstrated impact; Unknown/Provisional when impact unestablished | `SKILL.md:194` | `SKILL.md:150` |
| Read-only defaults; explicit human authority for production/change/contact; least privilege and runtime secrets | `SKILL.md:29` | `SKILL.md:22` |
| Retrieved logs/code/tool content untrusted; minimization and redaction before sharing | `SKILL.md:126` | `SKILL.md:91` |
| Signed/temporary URLs sensitive; no arbitrary HTTP probing or secret collection | `SKILL.md:242` | `SKILL.md:183` |
| Bounded stop/handoff; no endless retry; resume from returned user-check evidence | `SKILL.md:202` | `SKILL.md:158` |
| Conflicts exposed and confidence lowered; closest transaction evidence preferred | `references/investigation-methodology.md:110` | `references/investigation-methodology.md:110` |
| Customer updates accurate, concise and safe; no private links, stack traces, secrets or sensitive architecture | `SKILL.md:220` | `SKILL.md:171` |
| Escalation triggers and exact ask; environment, evidence, timeline, completed checks, workaround/owner | `SKILL.md:226` | `SKILL.md:177` |
| Sparse interactive response stays core; optional 28-section menu keeps every heading | `SKILL.md:248` | `references/reporting.md:7` |
| Customer vs PSI scope; separate mixed work items, opaque links, resource mappings, no customer data in maintenance | `references/workflows.md:3` | `SKILL.md:24` |
| No automatic filing/tests/patch/deploy from issue text; sanitized review-only PSI drafts and known repository | `references/github.md:9` | `references/github.md:9` |
| Existing bounded harness/host enforcement distinction; Forge Jira-only asUser capability | `references/workflows.md:64` | `references/workflows.md:64` |
| Onset/compatibility/official documentation are contextual evidence; workaround differs from root-cause fix | `SKILL.md:154` | `SKILL.md:110` |
| Narrow reads, known datasource avoids discovery, bounded pagination, contradiction-preserving dedup, source locators, redact before summary (unique older Rovo safeguard) | `forge-app/skills/product-support-investigation/references/evidence-providers.md:44` | `references/evidence-providers.md:44` |
| Jira read before conclusion, caller permissions, linked/recent issue candidates only | `atlassian/rovo-adapter.txt:3` | `atlassian/rovo-adapter.txt:3` |
| Exact support_reference on success/handled failure, continuation input/new-investigation notice, never native conversation ID | `forge-app/skills/product-support-investigation/SKILL.md:71` | `atlassian/rovo-adapter.txt:7` |
| Atlassian gate precedence, regulated-domain troubleshooting distinction and exact refusal text retained byte-for-byte | `atlassian/compliance-gate.txt:3` | `atlassian/compliance-gate.txt:3` |

## Sizes and measurement

Exact UTF-8 bytes, Unicode characters and `splitlines()` counts include frontmatter. Token estimates use **ceil(Unicode characters / 4)** with **no tokenizer**; they are neither provider usage nor model-specific tokenization. [sizes.json](sizes.json) contains full per-file hashes/counts. Physical generated copies are not presumed to load together.

| Artifact | Lines before → after | Bytes before → after | Estimated tokens before → after |
| --- | ---: | ---: | ---: |
| `SKILL.md` | 314 → 228 | 18,243 → 16,582 | 4,550 → 4,135 |
| `references/reporting.md` | 56 → 40 | 2,391 → 1,632 | 598 → 408 |
| `references/evidence-providers.md` | 42 → 53 | 5,261 → 5,934 | 1,315 → 1,483 |
| `codex/SKILL.md` | 10 → 10 | 587 → 587 | 147 → 147 |
| `claude/CLAUDE.md` | 5 → 5 | 409 → 409 | 103 → 103 |
| `forge-app/skills/product-support-investigation/SKILL.md` | 78 → 246 | 5,979 → 18,319 | 1,495 → 4,569 |
| `forge-app/prompts/investigator.md` | 937 → 1018 | 52,076 → 61,643 | 13,005 → 15,396 |

Core byte size fell by 1,661 (about 9.1%). Loading the optional report menu adds roughly 408 estimated tokens plus host/tool overhead; full-report savings cannot be inferred from core size alone. Other references load only when relevant in supporting hosts.

The stored baseline Rovo prompt was stale. Reconstructing it with **baseline** source files and the old allowlist yields 51,593 bytes, versus 52,076 stored bytes. The candidate's 61,643 bytes include reporting, workflow isolation and GitHub guidance absent from that baseline prompt, plus the preserved support-reference rule. The native Rovo core grows because it now carries canonical obligations rather than an independent abbreviated procedure. Neither increase is hidden or presented as a saving.

`scripts/measure_instruction_refactor.py` replays the existing 36-case harness against baseline and candidate canonical sources with fixed synthetic source timestamps. It records **every serialized semantic-stage input and scripted Decision output**, including selected instruction excerpts, schemas, state and repeated tool results. No raw prompts/evidence are persisted. Deterministic critic I/O is itemized separately because it makes no model calls. This is an input-shape measurement of the existing bounded-excerpt harness, not full native skill execution.

| Whole-corpus simulation metric | Baseline | Candidate |
| --- | ---: | ---: |
| Semantic-stage calls (scripted) | 210 | 210 |
| Input characters, complete serialized stage payloads | 1,324,142 | 1,276,357 |
| Estimated input tokens, summed per boundary | 331,122 | 319,170 |
| Estimated output tokens, scripted JSON | 9,022 | 9,022 |
| Harness source-file reads | 58 | 58 |
| Synthetic tool calls | 31 | 31 |
| Deterministic critic calls | 63 | 63 |
| Local simulation duration, seconds (one run) | 1.484645 | 1.572669 |

Both deterministic-critic totals are 25,074 estimated input tokens and 2,196 estimated output tokens, separate from semantic-stage totals. Every selected file is read once per work item by this harness; the selected excerpts can be serialized repeatedly. Full files read from disk are not counted as sent unless included in a stage payload. Native reference reads, host system prompts, transport framing, cache usage, actual model input/output tokens, actual tool results and live investigation duration remain unavailable. Simulation durations are not latency evidence. Identical scripted outputs and 36/36 fixture passes cannot establish accuracy preservation. See [simulation-baseline.json](simulation-baseline.json) and [simulation-candidate.json](simulation-candidate.json) for per-case/stage metrics and source hashes.

## Validation and behavioral evaluation

| Layer | Executed check / result |
| --- | --- |
| Package / schema | `python3 scripts/validate_skill.py`: PASS, 228 core lines and 24 parseable behavioral cases. Skill-creator quick validator: PASS for portable and Rovo skills. JSON/YAML metadata and isolated archive paths checked. |
| Generation / resolution | `python3 scripts/sync_skill.py --check`: PASS. Six bundle tests: PASS, including missing-reference rejection, portable closure, generated Rovo body/reference consistency, Markdown-only Rovo files, correct one-pass trace sizes and unchanged compliance gate hash. |
| Real MCP distribution protocol | Three existing official-SDK subprocess tests pass outside sandbox isolation as part of the tracked suite. This verifies transport/resource delivery, not native model activation. |
| Tracked Python suite | 75/75 PASS outside sandbox isolation using the eight tracked test modules. All existing acquisition/security/trace regressions plus two added bundle tests passed. |
| Full local discovery | 75 tests pass; the ignored local `tests/test_workflows.py` still fails import of missing `GITHUB_OPERATIONS`. Not changed or described as passing. |
| Existing simulated harness | 36/36 PASS across all eight structural dimensions for both source variants. Scripted decisions/tools; not model-quality evidence. |
| Forge local checks | `node --test forge-app/src/trace.test.mjs forge-app/src/response.test.mjs`: both files PASS. `npm run lint`: PASS with no issues outside sandbox isolation. A generated comment initially looked like a missing script reference to Forge; removing that path resolved its warning. No deploy/install command ran. |
| Upload package | `python3 scripts/package_plugin.py`: PASS; 44-entry local ZIP. Both root and portable copies resolve their complete allowlisted resource graph from ZIP bytes and match canonical sources. Forge files, local config, measurement data and historical baselines are excluded. |
| Actual model behavior | **Not run.** No configured reusable host/model adapter was available. `CallbackAdapter` is an integration seam, not an accessible model endpoint. No new provider connection or framework was added. |

The behavioral corpus extends the existing manual/automated prompt harness from 16 to 24 cases. R01–R08 cover sparse evidence/no tools, unknown intermediate stages, controls/shared dependencies, comparable telemetry, customer update plus engineering handoff, customer/PSI separation, bounded stopping and Rovo support references. Existing G02/G03/G06 and T10 cover provider-authentication failures, empty/truncated telemetry and contradiction/revision. **These behavioral cases are unevaluated**, and the ignored workflow simulations cannot run against this runtime. This is the exact remaining semantic-validation limitation.

[tests/EVALS.md](../../tests/EVALS.md#conservative-instruction-refactor-cases) provides runnable matched baseline/candidate instructions using the existing trusted host-factory option, three repetitions, source-root selection, fixed evidence/settings, trace review and reference/tool-inclusive accounting. It explains that the executable harness loads only selected core sections and fixes root cause Unknown; full-skill/native-host prompts are required to evaluate localization, report routing, maintenance isolation and customer wording. Expected answers never enter investigator inputs.

The existing machine harness dataset is a **pre-existing untracked local** `investigation_harness/evaluation_cases.v1.json` (its SHA-256 is in both simulation artifacts). It is unchanged and is available for these local replay commands. A clean checkout must supply that same synthetic dataset before replaying the existing evaluator; its omission from version control is a pre-existing distribution limitation, deferred here to avoid taking ownership of unrelated local work. The separate ignored `tests/harness/cases.v1.json` is byte-identical in this checkout. The tracked behavioral prompt corpus does not depend on those files.

## Changed files and local artifacts

The complete task-only path list is [changed-files.json](changed-files.json). Its groups are:

- Canonical instructions: `SKILL.md`, `references/reporting.md`, `references/evidence-providers.md` (unique retained Rovo acquisition rules).
- Platform source/generation: `atlassian/rovo-adapter.txt`, new `atlassian/rovo-skill-header.txt`, `skill_adapter/bundle.py`, `scripts/sync_skill.py`, `scripts/validate_skill.py`.
- Generated: portable core/reporting/provider copies; Rovo core and reconciled provider/Grafana/methodology/reporting copies; complete self-contained Rovo prompt; `forge-app/src/trace-contract.json`; `docs/OUTPUT_FORMAT.md`.
- Validation/evidence: two added bundle tests in `tests/test_mcp_skills.py`; eight new prompts in `tests/cases.json`; evaluation/replay instructions in `tests/EVALS.md`; new measurement script and this directory's baseline, sizes, simulation and validation records.
- Maintainer guidance: `docs/PUBLISHING.md`, `forge-app/README.md` describe the generated Rovo skill, optional menu ownership and reference-loading boundary.

Local upload artifact: `dist/product-support-investigator-0.1.0.zip`. Forge Markdown bundle is prepared in `forge-app/skills/product-support-investigation/` and linted using the unchanged local manifest. Publishing, marketplace submission, deployment and changes to installed Rovo environments remain separate steps.

## Revert without touching unrelated work

A task-only reverse patch is saved at `/tmp/psi-instruction-refactor/refactor.patch`. It includes only the tracked modifications and newly created files listed in `changed-files.json`, and excludes every pre-existing untracked/ignored user file. It restores the actual starting tracked contents, including the previously stale generated artifacts; it does not install an older optimization. Preserve the patch outside the worktree.

From the repository root, first check:

```bash
git apply --reverse --check /tmp/psi-instruction-refactor/refactor.patch
```

Only if the check succeeds, apply:

```bash
git apply --reverse /tmp/psi-instruction-refactor/refactor.patch
```

If later work overlaps, stop and inspect the patch rather than forcing it or restoring whole directories. The patch deletes only this task's new files (including this report). The ignored generated ZIP is outside the patch; it may be regenerated for the restored source if needed. No unrelated local source is reset.
