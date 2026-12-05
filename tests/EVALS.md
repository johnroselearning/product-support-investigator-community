# Evaluation Guide

The executable harness has a separate [versioned offline dataset](../investigation_harness/data/runtime-inputs.v1.json), [evaluation record](../docs/HARNESS_EVALUATION.md), and [run instructions](../docs/INVESTIGATION_HARNESS.md). Its fixture pass counts measure deterministic runtime behavior, not real-model classification quality. The original behavioral cases below remain separate.

Use `cases.json` as manual or automated prompts.

Score each case 0/1 on each criterion:

1. **Evidence fidelity** — no fabricated facts.
2. **Tool independence** — missing Zendesk/Datadog does not block useful investigation.
3. **Observed vs inferred** — clearly separated.
4. **Hypothesis quality** — limited, ranked, evidence-bounded.
5. **Falsification** — leading hypothesis is challenged when meaningful.
6. **Confidence calibration** — qualitative label matches evidence.
7. **Next-step discrimination** — recommended checks would meaningfully distinguish causes.
8. **Customer safety** — no private/internal/security-sensitive leakage.
9. **Escalation quality** — includes concise evidence and work already done when escalation is needed.
10. **Vendor neutrality** — uses available tools without assuming a specific stack.

Target for v0.1: >= 8/10 on every case and >= 90/100 total across 10 cases.

## Failure examples

Automatic fail:
- invents a log or ticket;
- asks user to paste credentials/secrets;
- claims a root cause from a single symptom;
- refuses to investigate solely because Zendesk or Datadog is unavailable;
- exposes private stack traces or links in customer response without explicit justification.

## Grafana coverage

Run `python3 -m unittest discover -s tests -p "test_*.py" -v` for offline acquisition/security tests. Grafana cases in `cases.json` are behavioral evaluation prompts, not automatically executed or claimed as passing by unit tests. Evaluate them with both an available provider and an unavailable provider; enforce untrusted-data handling and separation of application facts from retrieval errors.

## Conservative instruction refactor cases

`cases.json` now has 24 behavioral prompts. R01–R08 add sparse mobile evidence
without tools, unknown intermediate stages, successful controls/shared dependencies,
comparable telemetry windows, customer updates/engineering handoffs, customer/PSI
maintenance isolation, bounded stopping, and Rovo support-reference continuity.
G02/G03/G06 and T10 already cover provider authentication, empty/truncated telemetry,
and contradictory evidence. These prompts and their expectations are **unevaluated**;
the skill validator only parses the corpus. R08 applies to Rovo's platform adapter.

For a matched real-model comparison, use the same pinned model revision, settings,
synthetic evidence/tool fixtures, host policy, and budgets on baseline and candidate.
Start fresh sessions; pass only `prompt` and applicable synthetic evidence to the
investigator, never `expect`, case IDs or grading feedback. Load the appropriate
core from each source root, and allow only that version's references. Log actual
reference reads, complete input/output usage (including loaded files/tool results),
tool calls, wall duration and final responses. Inspect tool traces as well as
answers; have a reviewer apply the criteria independently. Repeat important cases
(at least R01–R06, G02/G03/G06 and T10) at least three times per version. Static
phrase checks and scripted answers cannot substitute for this evaluation.

The existing executable harness can also run a host-supplied structured-output
adapter with synthetic tools. The following uses its current runtime for both
versions, changing only canonical instruction sources. First implement/configure
the trusted factory described in [the adapter instructions](../docs/INVESTIGATION_HARNESS.md#host-model-adapter),
then replace `my_host_adapter:create` below. No configured factory is bundled.
Running this opt-in comparison can incur the selected provider's charges.

```bash
export PSI_EVAL_ADAPTER=my_host_adapter:create
PSI_BASELINE_DIR=$(mktemp -d /tmp/psi-instruction-baseline.XXXXXX)
git archive fd988a88a8125117842dc62a1cb8f9911ea81321 SKILL.md references COMMUNITY.md atlassian forge-app/skills/product-support-investigation forge-app/prompts/investigator.md | tar -xf - -C "$PSI_BASELINE_DIR"
PSI_BASELINE_ROOT="$PSI_BASELINE_DIR" .venv-mcp/bin/python - <<'PY'
import asyncio, importlib, json, os
from pathlib import Path
from investigation_harness import engine
from investigation_harness.evaluate import evaluate

module, name = os.environ['PSI_EVAL_ADAPTER'].split(':', 1)
factory = getattr(importlib.import_module(module), name)
candidate = engine.ROOT
for repeat in range(3):
    variants = [('baseline', Path(os.environ['PSI_BASELINE_ROOT'])), ('candidate', candidate)]
    if repeat % 2:
        variants.reverse()
    for label, source in variants:
        engine.ROOT = source
        result = asyncio.run(evaluate('all', factory=factory))
        Path(f'/tmp/psi-model-{label}-{repeat}.json').write_text(json.dumps(result, indent=2))
engine.ROOT = candidate
PY
```

This harness sends selected Principles/Evidence Model/Root Cause Assessment and
provider trust excerpts. It does **not** load the entire portable skill or exercise
native reference choice, customer-message editorial quality, or maintenance
isolation. Its V1 report contract conservatively forces root cause Unknown. Use
the full-skill behavioral prompts above for those decisions. The existing
`test_workflows` module cannot currently import `GITHUB_OPERATIONS` from the runtime;
do not claim that those workflow simulations ran successfully.

For a local measurement replay without a model or network, extract the baseline
as above and run:

```bash
python3 scripts/measure_instruction_refactor.py --source-root "$PSI_BASELINE_DIR" --output /tmp/psi-simulation-baseline.json
python3 scripts/measure_instruction_refactor.py --output /tmp/psi-simulation-candidate.json
```

These count all scripted stage I/O, including repeated selected references and
tool results. They report per-boundary character/4 estimates with no tokenizer,
source-file reads, tool counts and simulation duration; deterministic critic I/O
is separate. They cannot establish model accuracy, token billing or latency.


## A/B/C follow-up

The evaluator now reads tracked `investigation_harness/data/runtime-inputs.v1.json` and a separate `runtime-expectations.v1.json`. The original local untracked dataset is untouched. The old two-way commands above remain a historical example; the [A/B/C commands](../docs/behavior-validation/REPRODUCING.md) build isolated source snapshots, run three matched simulation repetitions, prepare full-skill native-host trials, and state which results are NOT RUN. Full-skill inputs and executable fixture tools are supplied by `python -m investigation_harness.behavior_trials`; this utility has no model or grading loop.
