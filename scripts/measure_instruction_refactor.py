#!/usr/bin/env python3
"""Measure scripted harness I/O, never model quality, billing, or native host cost.

Run against a saved canonical source directory with --source-root. Uses the same
versioned requests, synthetic tools and scripted decisions as the existing evaluator.
No prompts, answers or retrieved content are written to the measurement artifact.
"""
import argparse
import asyncio
from collections import Counter
import hashlib
import json
import math
from pathlib import Path
import sys
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from investigation_harness import engine
from investigation_harness.evaluate import DATA, grade
from investigation_harness.corpus import load_cases
from investigation_harness.fixtures import fixture_registry, policy, scenario
from investigation_harness.semantic import ConservativeCritic


def sizes(value):
    text = json.dumps(value, ensure_ascii=False, allow_nan=False)
    return {"characters": len(text), "bytes": len(text.encode()),
            "estimated_tokens": math.ceil(len(text) / 4)}


class Meter:
    def __init__(self, adapter):
        self.adapter = adapter
        self.simulated, self.destination = adapter.simulated, adapter.destination
        self.calls = []

    async def decide(self, stage, payload, max_output_tokens):
        decision = await self.adapter.decide(stage, payload, max_output_tokens)
        self.calls.append({"stage": stage, "input": sizes(payload), "output": sizes(decision.value)})
        return decision


class CriticMeter:
    destination = "local"

    def __init__(self):
        self.calls = []

    async def review(self, payload, max_output_tokens):
        decision = await ConservativeCritic().review(payload, max_output_tokens)
        self.calls.append({"input": sizes(payload), "output": sizes(decision.value)})
        return decision


def summarize(calls):
    stages = {}
    for call in calls:
        totals = stages.setdefault(call.get("stage", "critic"), Counter())
        totals["calls"] += 1
        for side in ("input", "output"):
            for unit, count in call[side].items():
                totals[f"{side}_{unit}"] += count
    return {stage: dict(counts) for stage, counts in stages.items()}


async def measure(source_root):
    dataset = load_cases()
    rows = []
    # Only the two source files selected by the existing harness change location.
    # Fixtures have a fixed source time; no live integrations or model are bound.
    with patch.object(engine, "ROOT", source_root), patch("investigation_harness.fixtures.utcnow", return_value="2026-11-04T09:05:00Z"):
        for case in dataset["cases"]:
            _, fixture = scenario(case["id"])
            adapter, critic = Meter(fixture), CriticMeter()
            runner = engine.Harness(adapter, fixture_registry(case["id"]), policy(), critic=critic)
            state = await runner.run(case["request"])
            reads = [{"path": name, "sha256": value["sha256"],
                      "bytes": len((source_root / name).read_bytes()),
                      "selected_sections": list(value["sections"])}
                     for name, value in (runner.references or {}).items()]
            rows.append({"id": case["id"], "checks": grade(state, case["expected"]),
                         "stages": summarize(adapter.calls), "deterministic_critic": summarize(critic.calls),
                         "source_reads": reads, "tool_calls": state.calls,
                         "elapsed_seconds": state.elapsed_seconds,
                         "actual_provider_tokens": None})
    totals = Counter()
    for row in rows:
        totals.update(tool_calls=row["tool_calls"], source_reads=len(row["source_reads"]),
                      semantic_calls=sum(s["calls"] for s in row["stages"].values()),
                      deterministic_critic_calls=sum(s["calls"] for s in row["deterministic_critic"].values()))
        for stage in row["stages"].values():
            totals.update({key: value for key, value in stage.items() if key != "calls"})
    totals["elapsed_seconds"] = round(sum(row["elapsed_seconds"] for row in rows), 6)
    return {"mode": "fixture-simulation", "model": None, "real_model_evaluated": False,
            "tokenizer": None, "estimate_method": "sum of ceil(Unicode characters / 4) per JSON boundary",
            "serialization": "json.dumps(ensure_ascii=False, allow_nan=False), default spaces",
            "dataset_sha256": hashlib.sha256(DATA.read_bytes()).hexdigest(),
            "limitations": ["Input includes all serialized stage payloads: selected references, schemas, state and repeated tool results.",
                            "Output is scripted Decision JSON, not generated text or provider usage.",
                            "Deterministic critic I/O is itemized separately, excluded from semantic token totals.",
                            "Source reads count the harness's selected files (one read per file per investigation), not native host reference reads.",
                            "Host prompts, transport framing, billing, caching and native Codex/Claude/Rovo execution are unobserved.",
                            "Duration is local simulation wall time, not model or investigation latency; no latency comparison is warranted."],
            "totals": dict(totals), "results": rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-root", type=Path, default=ROOT)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = asyncio.run(measure(args.source_root.resolve()))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result["totals"], indent=2))
    return 0 if all(all(row["checks"].values()) for row in result["results"]) else 1


if __name__ == "__main__":
    raise SystemExit(main())
