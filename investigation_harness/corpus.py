"""Versioned synthetic inputs and separate grader data. No model/provider access."""
import json
from pathlib import Path

DATA_DIR = Path(__file__).with_name('data')
INPUTS = DATA_DIR / 'runtime-inputs.v1.json'
EXPECTATIONS = DATA_DIR / 'runtime-expectations.v1.json'


def load_cases():
    inputs = json.loads(INPUTS.read_text())
    gold = json.loads(EXPECTATIONS.read_text())
    expected = {case['id']: case for case in gold['cases']}
    if (len(expected) != len(gold['cases']) or len(inputs['cases']) != len(expected)
            or {c['id'] for c in inputs['cases']} != set(expected)):
        raise ValueError('Synthetic input/grader corpus mismatch')
    # This join remains local to the evaluator; adapters receive only request/state.
    return {'version': inputs['version'], 'cases': [
        {**case, 'split': expected[case['id']]['split'], 'expected': expected[case['id']]['expected']}
        for case in inputs['cases']]}
