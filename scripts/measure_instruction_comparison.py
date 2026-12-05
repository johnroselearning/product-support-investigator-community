#!/usr/bin/env python3
"""Measure A/B/C packages, loadable resources and scripted I/O separately.

No model is contacted. Optional cached tiktoken assets are used when available;
otherwise all token figures remain explicitly character/4 estimates.
"""
import argparse
import asyncio
from hashlib import sha256
import json
import math
from pathlib import Path
import sys
from unittest.mock import patch
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.measure_instruction_refactor import measure


def tokenizer():
    try:
        import tiktoken
        # Cached assets only; this measurement must not fetch a vocabulary online.
        with patch('tiktoken.load.read_file', side_effect=ValueError('Tokenizer asset not cached')):
            encoding = tiktoken.get_encoding('cl100k_base')
        return encoding, {'library': 'tiktoken', 'encoding': 'cl100k_base',
                          'model_matched': False, 'meaning': 'Proxy encoding; not provider billing'}
    except (ImportError, ValueError, OSError):
        return None, {'library': None, 'encoding': None, 'estimate_method': 'ceil(Unicode characters / 4) per file/boundary'}


ENCODING, TOKENIZER = tokenizer()


def size(data):
    text = data.decode('utf-8')
    return {'bytes': len(data), 'characters': len(text), 'lines': len(text.splitlines()),
            'estimated_tokens': math.ceil(len(text) / 4),
            'tokenizer_tokens': len(ENCODING.encode(text, disallowed_special=())) if ENCODING else None,
            'sha256': sha256(data).hexdigest()}


def group(files):
    rows = {name: size(data) for name, data in files.items()}
    return {'file_count': len(rows), 'bytes': sum(r['bytes'] for r in rows.values()),
            'estimated_tokens': sum(r['estimated_tokens'] for r in rows.values()),
            'tokenizer_tokens': sum(r['tokenizer_tokens'] for r in rows.values()) if ENCODING else None,
            'files': rows}


def tree(path):
    return {p.relative_to(path).as_posix(): p.read_bytes() for p in sorted(path.rglob('*'))
            if p.is_file() and p.suffix in ('.md', '.py') and '__pycache__' not in p.parts}


async def compare(snapshots, repeats):
    if repeats < 3:
        raise ValueError('At least three matched simulation repetitions are required')
    source = json.loads((snapshots / 'snapshot-manifest.json').read_text())
    result = {'tokenizer': TOKENIZER, 'source_snapshot_manifest_sha256': sha256((snapshots / 'snapshot-manifest.json').read_bytes()).hexdigest(),
              'actual_model_execution': 'NOT RUN', 'native_host_execution': 'NOT RUN',
              'variants': {}, 'scripted_excerpts': [],
              'limits': ['Packaged bytes, potentially loadable text and actual model input are distinct.',
                         'Load profiles are hypothetical selections, not observed reference reads.',
                         'No provider input/output usage, complete native tool registry, host prompts, cache or live latency is available.',
                         'Rovo prepared resource bytes are not a measured Forge deployment archive.',
                         'A/B retain the baseline native skill; C generates a canonical native body. Do not attribute that coverage expansion to deduplication.']}
    for label in ('A', 'B', 'C'):
        root = snapshots / label
        portable = tree(root / 'skills/product-support-investigator')
        core = portable['SKILL.md']
        report = portable['references/reporting.md']
        bundle = {name: (root / name).read_bytes() for name in source['variants'][label]['explicit_bundle_paths']}
        archive = next((root / 'dist').glob('*.zip'))
        with ZipFile(archive) as zipped:
            package = {'zip_bytes': archive.stat().st_size, 'uncompressed_bytes': sum(i.file_size for i in zipped.infolist()),
                       'entries': len(zipped.infolist()), 'note': 'Same shared archive serves Codex and Claude; includes root and generated copies plus the other skill. ZIP headers/timestamps are not model input.'}
            shipped = {n.removeprefix('skills/product-support-investigator/'): zipped.read(n) for n in zipped.namelist()
                       if n.startswith('skills/product-support-investigator/')}
        report_files = {'SKILL.md': core} if label == 'A' else {'SKILL.md': core, 'references/reporting.md': report}
        result['variants'][label] = {
            'generator_sha256': source['variants'][label]['generator_sha256'],
            'codex': {'repository_adapter': size((root / 'codex/SKILL.md').read_bytes()), 'core': size(core), 'packaged_skill_resources': group(shipped),
                      'potentially_loadable_skill_text': group(portable), 'shared_plugin_archive': package,
                      'hypothetical_sparse_read': group({'SKILL.md': core}), 'hypothetical_full_report_read': group(report_files),
                      'actual_model_input': None},
            'claude': {'repository_adapter': size((root / 'claude/CLAUDE.md').read_bytes()), 'same_portable_bytes_as_codex': True, 'core': size(core),
                       'packaged_skill_resources': group(shipped), 'potentially_loadable_skill_text': group(portable),
                       'shared_plugin_archive': package, 'actual_model_input': None},
            'mcp': {'explicit_inert_file_text': group(bundle),
                    'legacy_get_skill': 'Returns entire explicit bundle plus metadata; no conditional fallback mode.',
                    'actual_model_input': None},
            'rovo': {'agent_prompt': size((root / 'forge-app/prompts/investigator.md').read_bytes()),
                     'declared_prompt_resources': group(tree(root / 'forge-app/prompts')),
                     'prepared_native_skill_body': size((root / 'forge-app/skills/product-support-investigation/SKILL.md').read_bytes()),
                     'prepared_native_skill_resources': group(tree(root / 'forge-app/skills/product-support-investigation')),
                     'default_template_registers_native_skill': False,
                     'forge_deployment_archive_bytes': None, 'actual_model_input': None}}
    for repeat in range(repeats):
        order = ('A', 'B', 'C')[repeat % 3:] + ('A', 'B', 'C')[:repeat % 3]
        for label in order:
            measured = await measure(snapshots / label)
            result['scripted_excerpts'].append({'variant': label, 'repeat': repeat + 1,
                'mode': 'scripted-fixture-adapters; no model execution', 'dataset_sha256': measured['dataset_sha256'],
                'totals': measured['totals'], 'all_structural_checks_pass': all(all(r['checks'].values()) for r in measured['results']),
                'cases': [{'id': r['id'], 'stages': r['stages'], 'deterministic_critic': r['deterministic_critic'],
                           'tool_calls': r['tool_calls'], 'source_reads': r['source_reads']} for r in measured['results']]})
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--snapshots', type=Path, required=True)
    parser.add_argument('--repeats', type=int, default=3)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    measured = asyncio.run(compare(args.snapshots.resolve(), args.repeats))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(measured, indent=2) + '\n')
    print(json.dumps({label: {'portable_core_bytes': r['codex']['core']['bytes'],
                             'rovo_prompt_bytes': r['rovo']['agent_prompt']['bytes'],
                             'native_body_bytes': r['rovo']['prepared_native_skill_body']['bytes']}
                      for label, r in measured['variants'].items()}, indent=2))
    if not all(row['all_structural_checks_pass'] for row in measured['scripted_excerpts']):
        raise SystemExit('One or more scripted structural checks failed; inspect the measurement artifact.')
