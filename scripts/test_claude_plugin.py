#!/usr/bin/env python3
"""Verify native Claude Plugin identity and generated manual skill routing."""
import argparse
import json
from pathlib import Path
import zipfile
import yaml

p = argparse.ArgumentParser()
p.add_argument('--project-root', default='.')
p.add_argument('--version', required=True)
a = p.parse_args()
root = Path(a.project_root)
cfg = yaml.safe_load((root / 'gpt-project.yaml').read_text())
ident = cfg['project']['id']
ids = {s['id'] for s in cfg['skills']['definitions']}
with zipfile.ZipFile(root / 'dist' / f'{ident}-claude-plugin-{a.version}.zip') as z:
    assert z.testzip() is None
    manifest = json.loads(z.read('.claude-plugin/plugin.json'))
    assert manifest['name'] == ident and manifest['version'] == a.version
    router = z.read('skills/start/SKILL.md').decode()
    assert 'disable-model-invocation: true' in router and '$ARGUMENTS' in router
    assert {n.split('/')[1] for n in z.namelist() if n.startswith('skills/') and n.endswith('/SKILL.md')} == ids | {'start'}
    for skill in ids:
        assert f'/{ident}:{skill}' in router, skill
    assert not any(n.startswith('skills/start/scripts/') for n in z.namelist())
print('PASS: Claude Plugin identity, version and native start router')
