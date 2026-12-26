# Verification — realizing_emptiness

Run these checks from a clean checkout:

```bash
uv run --frozen pytest tests/ --cov=src --cov-fail-under=90
```

| Surface | Verified by |
| --- | --- |
| Tests | CI runs release-manifest validation, the pytest suite with coverage, documentation and inventory contract checks, and manuscript validation. |
| Repository standard | `scripts/check_compliance.py --root .` from the docxology public repository standard tooling |
| Manuscript sources | every section listed in `docs/manuscript/config.yaml` exists, is non-empty, and contains no unresolved placeholders |
| Versioning | version `3.0.1` is aligned across `pyproject.toml`, `CITATION.cff`, `CHANGELOG.md`, and package metadata where present |

## Expected results

All commands above pass from a clean checkout. Record exact command output when
changing results, figures, or manuscript claims.
