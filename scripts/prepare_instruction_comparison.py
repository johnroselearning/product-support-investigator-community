#!/usr/bin/env python3
"""Build isolated A/B/C source snapshots, executing each corresponding generator.

Never resets the caller's checkout. C is a frozen instruction-source patch, not
whatever uncommitted instructions happen to be present when this script runs.
"""
import argparse
import ast
import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tarfile

ROOT = Path(__file__).resolve().parents[1]
RECORDS = ROOT / 'docs/behavior-validation'
BASE_REV = 'fd988a88a8125117842dc62a1cb8f9911ea81321'


def digest(data):
    return hashlib.sha256(data).hexdigest()


def inventory(folder):
    return {p.relative_to(folder).as_posix(): digest(p.read_bytes())
            for p in sorted(folder.rglob('*')) if p.is_file() and not any(
                part in ('__pycache__', 'dist', '.git') for part in p.relative_to(folder).parts)}


def extract_baseline(target):
    data = subprocess.check_output(['git', 'archive', '--format=tar', BASE_REV], cwd=ROOT)
    with tarfile.open(fileobj=io.BytesIO(data)) as archive:
        for member in archive.getmembers():
            relative = Path(member.name)
            if relative.is_absolute() or '..' in relative.parts or not (member.isdir() or member.isfile()):
                raise ValueError(f'Unsafe baseline archive member: {member.name}')
            path = target / relative
            if member.isdir():
                path.mkdir(parents=True, exist_ok=True)
            else:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(archive.extractfile(member).read())
                path.chmod(member.mode)


def explicit_bundle(snapshot):
    tree = ast.parse((snapshot / 'skill_adapter/bundle.py').read_text())
    return next(ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign)
                and any(isinstance(t, ast.Name) and t.id == 'FILES' for t in n.targets))


def build(output):
    if output.exists() and any(output.iterdir()):
        raise ValueError('Output must be new or empty; snapshots are never overwritten')
    output.mkdir(parents=True, exist_ok=True)
    provenance = {'baseline_revision': BASE_REV, 'builder_sha256': digest(Path(__file__).read_bytes()),
                  'python': sys.version, 'variants': {}}
    for label, patch_name in (('A', None), ('B', 'consolidation-source.patch'), ('C', 'candidate-source.patch')):
        target = output / label
        target.mkdir()
        extract_baseline(target)
        if patch_name:
            subprocess.run(['git', 'apply', '--unidiff-zero', str(RECORDS / patch_name)], cwd=target, check=True)
        before = inventory(target)
        # Run the actual source generator. A/B intentionally retain the old native
        # skill because that historical generator does not produce it.
        generated = subprocess.run([sys.executable, 'scripts/sync_skill.py'], cwd=target,
                                   capture_output=True, text=True, check=True)
        checked = subprocess.run([sys.executable, 'scripts/sync_skill.py', '--check'], cwd=target,
                                 capture_output=True, text=True, check=True)
        packed = subprocess.run([sys.executable, 'scripts/package_plugin.py'], cwd=target,
                                capture_output=True, text=True, check=True)
        after = inventory(target)
        provenance['variants'][label] = {
            'source_revision': BASE_REV, 'source_patch': patch_name,
            'source_patch_sha256': digest((RECORDS / patch_name).read_bytes()) if patch_name else None,
            'source_tree_sha256': digest(json.dumps(before, sort_keys=True).encode()),
            'source_files': before, 'generated_files': after,
            'generator_sha256': after['scripts/sync_skill.py'],
            'bundle_definition_sha256': after['skill_adapter/bundle.py'],
            'generation_check': checked.stdout.strip(),
            'generation_output': generated.stdout.strip(), 'package_output': packed.stdout.strip(),
            'explicit_bundle_paths': list(explicit_bundle(target)),
            'model_execution': 'NOT RUN'}
    (output / 'snapshot-manifest.json').write_text(json.dumps(provenance, indent=2) + '\n')
    return provenance


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = build(args.output.resolve())
    print(json.dumps({k: {'generator_sha256': v['generator_sha256'], 'source_tree_sha256': v['source_tree_sha256']}
                      for k, v in result['variants'].items()}, indent=2))
