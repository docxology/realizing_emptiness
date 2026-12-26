# Getting started

Source-faithful, fully reproducible software operationalizing the formalisms of "There is no self-evidence: A physics of emptiness realisation" (Sandved-Smith, Fields, Doctor, Laukkonen & Hohwy, 2026).

## Install and run local checks

```bash
uv sync --frozen --extra dev
uv run --frozen python scripts/check_release_manifest.py
```

## Verification

```bash
uv run --frozen pytest tests/ --cov=src --cov-fail-under=90
```

Inspect [../verification.md](../verification.md) for what each check proves and
[../repository-standard.md](../repository-standard.md) for the repository
contract. See [../README.md](../README.md) for the documentation front door.
