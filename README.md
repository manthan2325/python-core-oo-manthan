# Python Programming

Python assignments and practice problems completed as part of the
BridgeLabz training program.

## Topic 6 - Virtual Environments and pip

Run the demos from the repository root with Bash, Python 3.11 or newer, and access to PyPI. Each demo creates disposable virtual environments and removes them when it exits.

## Task Update

### Problem 6.1 - New Developer Onboarding Environment

- Created and activated an isolated virtual environment, installed Requests, and verified the interpreter with `sys.prefix`.

```bash
bash t06-p01-Onboarding-Environment/demo.sh
```

### Problem 6.2 - Reproducible Build for Deployment

- Froze the exact installed versions, rebuilt them in a second environment, and compared both package lists with `diff`.

```bash
bash t06-p02-Reproducible-Build/demo.sh
```

### Problem 6.3 - Separating Runtime and Developer Dependencies

- Declared Requests as a runtime dependency and pytest, Ruff, and mypy in the `dev` extra. Compared clean runtime and development installations.

```bash
bash t06-p03-Runtime-and-Dev-Dependencies/demo.sh
```

### Problem 6.4 - Resolving a Dependency Conflict

- Reproduced the conflict with two local SDK packages, then upgraded the legacy SDK to a compatible version and verified the result with `pip check`. The constraint narrows the allowed versions after the upgrade.

```bash
bash t06-p04-Dependency-Conflict/demo.sh
```

### Problem 6.5 - Supply-Chain Security Audit and Hash-Locked Install

- Audited a historical pin without installing it, moved to an audited hash-locked dependency, and added a GitHub Actions check for the lock file.

```bash
python -m venv .venv-audit
source .venv-audit/bin/activate
python -m pip install pip-audit pip-tools
bash t06-p05-Supply-Chain-Audit/demo.sh
```

Regenerate the lock from the exercise directory when you update the dependency.

```bash
cd t06-p05-Supply-Chain-Audit
pip-compile --upgrade --generate-hashes --no-emit-index-url --no-emit-trusted-host -o requirements.lock requirements.in
```

The exercise includes a GitHub Actions workflow template. To enable it, place
`t06-p05-Supply-Chain-Audit/topic-06-dependency-audit.yml` under
`.github/workflows/` using a GitHub account or token with workflow write access.
The workflow fails if the audit reports a vulnerability or hash verification
fails.
