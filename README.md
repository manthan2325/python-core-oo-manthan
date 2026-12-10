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
