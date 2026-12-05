#!/usr/bin/env python3
"""Check synthetic request provenance/drift and separation from grader data."""
import json
from pathlib import Path
import re
import sys
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from investigation_harness.corpus import INPUTS, load_cases
from investigation_harness.fixtures import scenario


def validate_corpus():
    dataset = load_cases()
    with patch('investigation_harness.fixtures.utcnow', return_value='2026-11-04T09:05:00Z'):
        generated = [{'id': c['id'], 'request': scenario(c['id'])[0]} for c in dataset['cases']]
    public = json.loads(INPUTS.read_text())
    if public['cases'] != generated:
        raise ValueError('Public requests drifted from deterministic synthetic scenario code')
    text = json.dumps(public)
    if '"expected"' in text or '"split"' in text:
        raise ValueError('Grader material in public inputs')
    # All URLs emitted by this synthetic source must use reserved .invalid names.
    from urllib.parse import urlsplit
    for url in re.findall(r'https?://[^\s"\\]+', text):
        if not (urlsplit(url).hostname or '').endswith('.invalid'):
            raise ValueError('Non-synthetic URL in fixture requests')
    return len(generated)


def validate_behavior_fixtures():
    from investigation_harness.behavior_trials import INPUTS as behavior_inputs, cases, investigator_input
    public = cases()
    gold = json.loads(behavior_inputs.with_name('behavior-expectations.v1.json').read_text())['cases']
    if len({c['id'] for c in public}) != len(public) or {c['id'] for c in public} != {c['id'] for c in gold}:
        raise ValueError('Behavior input/grader mismatch')
    for case in public:
        for binding in case['tools'].values():
            if not set(binding['allowed_scope']).issubset(binding['schema']['properties']):
                raise ValueError('Fixture scope cannot be expressed by its tool schema')
        exported = investigator_input(case['id'])
        if set(exported) & {'expected', 'expect', 'responses'}:
            raise ValueError('Grader or hidden responses in investigator export')
    from urllib.parse import urlsplit
    for url in re.findall(r'https?://[^\s"\\]+', json.dumps(public)):
        if not (urlsplit(url).hostname or '').endswith('.invalid'):
            raise ValueError('Non-synthetic URL in behavioral fixtures')
    return len(public)


if __name__ == '__main__':
    print(f'PASS: {validate_corpus()} deterministic synthetic requests; separate grader file')
    print(f'PASS: {validate_behavior_fixtures()} synthetic full-skill inputs; scoped fixture tools; separate grader file')
