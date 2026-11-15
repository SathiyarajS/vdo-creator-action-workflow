"""Syntax-check every script inside the workflows, so a broken one fails here, on
the change, and never in a film run.

For every `run:` step: the shell script must parse (bash -n), and every embedded
Python snippet (python - <<'PY' ... PY) must compile. ${{ ... }} expressions are
replaced by a placeholder first, as GitHub would fill them in.

It also refuses a line that is only `[ test ] && command`: under GitHub's `bash -e`
a false test there can end the step as failed when it is the last command of the
step or of a { } group (a clean fact check once failed a Claude film this way).
Write `if [ test ]; then command; fi`, or end the line with `|| true`.

And it refuses `inputs.X != false` / `inputs.X == false` anywhere in a workflow: on a
scheduled run every input is null, and GitHub compares null and false as equal, so
a setting meant to default on is silently off (the Grip Short was never built on
scheduled Claude films this way). Write `format('{0}', inputs.X) != 'false'`.
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

TEST_AND = re.compile(r'^\s*\[\[? .*\]\]? && (?!.*\|\| true\s*$)', re.M)
NULL_FALSE = re.compile(r'inputs\.[\w-]+\s*[!=]=\s*false\b')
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
    for line in TEST_AND.findall(text):
        problems.append(f'{label}: a bare "[ test ] && command" line can fail the step; '
                        f'use if/then or add "|| true": {line.strip()}')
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
        for n, line in enumerate(path.read_text().splitlines(), 1):
            if NULL_FALSE.search(line):
                problems.append(f'{path.name}:{n}: an input compared with false is null on a '
                                f"scheduled run, and null equals false; use format('{{0}}', "
                                f"inputs.X) != 'false': {line.strip()}")
        for label, script in scripts(path):
            count += 1
            problems += check(label, script)
    for p in problems:
        print(f'::error::{p}')
    print(f'{count} scripts checked, {len(problems)} problem(s)')
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
