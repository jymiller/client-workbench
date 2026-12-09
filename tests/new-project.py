# SPDX-License-Identifier: Apache-2.0
from pathlib import Path
import subprocess
import tempfile
import sys

root=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as temp:
    target=Path(temp)/'new-project'
    command=[sys.executable,str(root/'scripts/new-project.py'),str(target),'--name','New "Project" <sample>']
    subprocess.run(command,check=True)
    assert (target/'index.html').is_file()
    assert (target/'assets/result.svg').is_file()
    assert (target/'LICENSES/CC-BY-4.0.txt').is_file()
    assert (target/'docs/SHOWCASE.md').is_file()
    assert (target/'scripts/new-project.py').is_file()
    assert not (target/'.git').exists()
    assert not (target/'BRIEF.md').exists()
    assert 'New \\"Project\\" <sample>'.replace('\\\\','\\') in (target/'client-data.js').read_text()
    before=(target/'client-data.js').read_bytes()
    assert subprocess.run(command,capture_output=True).returncode!=0
    assert before==(target/'client-data.js').read_bytes()
print('PASS: New standalone project, safe quoted branding, preserved assets/notices, no history and no overwrite.')
