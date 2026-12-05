#!/usr/bin/env python3
"""Static A/B ablation checks; not semantic behavioral evaluation."""
import argparse
import json
from pathlib import Path
import re


def section(text, heading):
    return text.split('## ' + heading + '\n', 1)[1].split('\n## ', 1)[0]


def verify(root):
    a, b, c = [root / label for label in ('A', 'B', 'C')]
    original, consolidated = [(p / 'SKILL.md').read_text() for p in (a, b)]
    stable = ('Evidence Model', 'Optional Evidence Sources', 'Onset, Changes, Compatibility, and Known Issues',
              'Hypotheses', 'Root Cause Assessment', 'Failure Scope and Severity', 'Customer Communication',
              'Temporary and Signed URLs', 'Community Boundary', 'Final Quality Gate')
    for heading in stable:
        if section(original, heading) != section(consolidated, heading):
            raise ValueError('Unexpected B change in retained section: ' + heading)
    unchanged = ('atlassian/compliance-gate.txt', 'atlassian/rovo-adapter.txt',
                 'references/evidence-providers.md', 'references/workflows.md', 'references/github.md',
                 'forge-app/skills/product-support-investigation/SKILL.md')
    for name in unchanged:
        if (a / name).read_bytes() != (b / name).read_bytes():
            raise ValueError('Unexpected B coverage/source expansion: ' + name)
    if '## Request Scope\n' in consolidated or '→ `references/workflows.md`' in consolidated:
        raise ValueError('C activation-scope expansion leaked into B')
    menu = re.findall(r'^\d+\. .+$', original.split('For Standard investigations, use relevant sections from:\n\n', 1)[1].split('\n\nSuggested commands', 1)[0], re.M)
    for target in (b, c):
        if re.findall(r'^\d+\. .+$', (target / 'references/reporting.md').read_text(), re.M) != menu:
            raise ValueError('Report coverage changed')
    if len(menu) != 28:
        raise ValueError('Unexpected baseline menu')
    return {'mode': 'static-source-ablation', 'status': 'PASS', 'unchanged_sections': list(stable),
            'unchanged_A_B_sources': list(unchanged), 'report_menu_sections': len(menu),
            'semantic_equivalence': 'NOT PROVEN', 'actual_model_behavior': 'NOT RUN'}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--snapshots', type=Path, required=True)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    result = verify(args.snapshots)
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))
