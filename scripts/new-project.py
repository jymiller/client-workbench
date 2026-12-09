#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Create a fresh standalone workbench from the fictional example."""
import argparse
import json
from pathlib import Path
import re
import shutil

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('destination', type=Path, help='A new directory; existing directories are never overwritten')
parser.add_argument('--name', required=True, help='Project or studio name')
args = parser.parse_args()
source = Path(__file__).resolve().parents[1]
target = args.destination.expanduser().resolve()
if not args.name.strip():
    parser.error('--name must contain text')
if target.exists():
    parser.error('Destination already exists; choose a new directory')
if source == target or source in target.parents:
    parser.error('Destination must be outside the template directory')
target.mkdir(parents=True)
for name in ['index.html', 'styles.css', 'app.js', 'client-data.js', 'README.md', 'METHOD.md', 'LICENSE', 'NOTICE', 'LICENSING.md', 'CITATION.cff', '.gitignore']:
    shutil.copyfile(source / name, target / name)
for name in ['assets', 'LICENSES', 'docs', 'scripts', 'tests']:
    shutil.copytree(source / name, target / name, ignore=shutil.ignore_patterns('__pycache__'))
data = (target / 'client-data.js').read_text()
for key, value in {'studio': args.name, 'pageTitle': args.name + ' · Client Workbench', 'footer': args.name + ' / fictional example — replace before client use'}.items():
    data = re.sub(r'^  '+key+r': .*,\s*$', lambda _: '  '+key+': '+json.dumps(value)+',', data, count=1, flags=re.MULTILINE)
(target / 'client-data.js').write_text(data)
print(f'Created {target}')
print('Open index.html. Edit client-data.js to replace the fictional example, including client context, evidence and dates.')
print('The demo label remains visible until you deliberately update it. No Git history, repository or deployment was created.')
