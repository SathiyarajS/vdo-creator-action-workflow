"""Syntax-check every script inside the workflows, so a broken one fails here, on
the change, and never in a film run.

For every `run:` step: the shell script must parse (bash -n), and every embedded
Python snippet (python - <<'PY' ... PY) must compile. ${{ ... }} expressions are
replaced by a placeholder first, as GitHub would fill them in.
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

HEREDOC = re.compile(r"python3?\s+-\s*<<-?\s*'?(\w+)'?[^\n]*\n(.*?)\n\s*\1\s*$", re.S | re.M)


def scripts(path):
    data = yaml.safe_load(path.read_text())
    for job_name, job in (data.get('jobs') or {}).items():
        for n, step in enumerate(job.get('steps') or [], 1):
            if 'run' in step:
                yield f"{path.name} / {job_name} / {step.get('name') or n}", step['run']


def check(label, script):
    problems = []
    text = re.sub(r'\$\{\{.*?\}\}', 'PLACEHOLDER', script, flags=re.S)
    with tempfile.NamedTemporaryFile('w', suffix='.sh', delete=False) as f:
        f.write(text)
    shell = subprocess.run(['bash', '-n', f.name], capture_output=True, text=True)
    if shell.returncode:
        problems.append(f'{label}: shell does not parse: {shell.stderr.strip()}')
    for match in HEREDOC.finditer(text):
        try:
            compile(match.group(2), label, 'exec')
        except SyntaxError as exc:
            problems.append(f'{label}: Python snippet does not compile: {exc}')
    return problems


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else '.github/workflows')
    problems, count = [], 0
    for path in sorted(root.glob('*.yml')):
        for label, script in scripts(path):
            count += 1
            problems += check(label, script)
    for p in problems:
        print(f'::error::{p}')
    print(f'{count} scripts checked, {len(problems)} problem(s)')
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
