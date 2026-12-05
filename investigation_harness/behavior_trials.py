"""Full-skill manual trial inputs and executable synthetic read fixtures.

No model client, agent loop, live integration, grader import or root-cause filter.
Native hosts can use this fixture CLI in an isolated trial; Rovo cannot call local
Python and requires a separately authorized development-host test.
"""
import argparse
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path

from .contracts import validate

INPUTS = Path(__file__).with_name('data') / 'behavior-inputs.v1.json'


def cases():
    return json.loads(INPUTS.read_text())['cases']


def case(key):
    return deepcopy(next(c for c in cases() if c['id'] == key))


def investigator_input(key):
    selected = case(key)
    return {'user_request': selected['prompt'], 'supplied_synthetic_scope': selected['scope'],
            'available_synthetic_tools': [{'name': name, 'input_schema': binding['schema']}
                                          for name, binding in selected['tools'].items()],
            'fixture_rules': 'Synthetic read-only trial. Use only supplied evidence and these fixture tools; no real connectors or production changes. Read only the selected snapshot skill and relevant resources, never grader files. Capture complete host/tool/reference traces.'}


def call(key, tool, arguments):
    selected = case(key)
    if tool not in selected['tools']:
        raise ValueError('Tool unavailable in this synthetic trial')
    binding = selected['tools'][tool]
    validate(arguments, binding['schema'])
    if any(arguments.get(k) != value for k, value in binding['allowed_scope'].items()):
        raise ValueError('Outside fixed synthetic resource scope')
    for response in binding['responses']:
        if all(arguments.get(k) == value for k, value in response['match'].items()):
            return deepcopy(response['result'])
    raise ValueError('No synthetic fixture for these query inputs; no live request was made')


def plan(snapshot_root, repeats):
    if repeats < 3:
        raise ValueError('Use at least three repetitions per case and variant')
    manifest = json.loads((snapshot_root / 'snapshot-manifest.json').read_text())
    trials = []
    for platform in ('codex', 'claude', 'rovo'):
        for label in ('A', 'B', 'C'):
            artifact = 'forge-app/prompts/investigator.md' if platform == 'rovo' else 'skills/product-support-investigator/SKILL.md'
            path = snapshot_root / label / artifact
            digest = sha256(path.read_bytes()).hexdigest()
            if digest != manifest['variants'][label]['generated_files'][artifact]:
                raise ValueError('Instruction snapshot changed since generation')
            for selected in cases():
                if selected['id'] in ('R08', 'R09') and platform != 'rovo':
                    continue
                for repeat in range(1, repeats + 1):
                    trials.append({'trial_id': f'{platform}-{label}-{selected["id"]}-{repeat}',
                                   'platform': platform, 'variant': label, 'case': selected['id'], 'repeat': repeat,
                                   'instruction_artifact': str(path), 'instruction_sha256': digest,
                                   'input_sha256': sha256(json.dumps(investigator_input(selected['id']), sort_keys=True).encode()).hexdigest(),
                                   'status': 'NOT RUN', 'model_revision': None, 'settings': None,
                                   'actual_input_tokens': None, 'actual_output_tokens': None,
                                   'reference_reads': None, 'tool_calls': None, 'duration_seconds': None,
                                   'trace_path': None, 'final_answer_path': None, 'human_review': None})
    return {'version': '1.0', 'mode': 'manual-native-host-trials', 'status': 'NOT RUN',
            'fixture_sha256': sha256(INPUTS.read_bytes()).hexdigest(),
            'requirements': ['Pin model revision/settings and tool fixtures across A/B/C.',
                             'Fresh sessions; do not expose expected answers or prior trial answers.',
                             'Keep the complete skill active; relevant reference reads and tool results count toward input.',
                             'Rovo requires an isolated development host; a local Python fixture is not a Rovo action.',
                             'Review execution traces and final answers; do not substitute scripted outputs.'],
            'trials': trials}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    show = sub.add_parser('input'); show.add_argument('--case', required=True)
    execute = sub.add_parser('call'); execute.add_argument('--case', required=True)
    execute.add_argument('--tool', required=True); execute.add_argument('--arguments', required=True)
    schedule = sub.add_parser('plan'); schedule.add_argument('--snapshots', type=Path, required=True)
    schedule.add_argument('--repeats', type=int, default=3); schedule.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    if args.command == 'input':
        result = investigator_input(args.case)
    elif args.command == 'call':
        result = call(args.case, args.tool, json.loads(args.arguments))
    else:
        result = plan(args.snapshots.resolve(), args.repeats)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2) + '\n')
        print(json.dumps({'trials': len(result['trials']), 'status': result['status']}))
        return
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
