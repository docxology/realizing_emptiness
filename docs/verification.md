# Verification — realizing_emptiness

Check the committed release manifest first, before any test or generator
can refresh it. Run the [project checks](../AGENTS.md) in a clean checkout.

```bash
uv run --frozen python scripts/check_release_manifest.py
uv run --frozen pytest tests/ --cov=src --cov-fail-under=90
```

| Surface | Verified by |
| --- | --- |
| Tests | CI runs release-manifest validation, the pytest suite with coverage, documentation and inventory contract checks, and manuscript validation. |
| Repository standard | `scripts/check_compliance.py --root .` from the docxology public repository standard tooling |
| Manuscript | Strict composition checks the ordered source list. The [rendering inputs](guides/manuscript-rendering.md) under `output/manuscript/` must contain all eight non-empty sections with no unresolved placeholders. |
| Versioning | version `3.0.1` is aligned across `pyproject.toml`, `CITATION.cff`, `CHANGELOG.md`, and package metadata where present |

## Expected results

The release check must report no drift. Record the tested revision and the
results of the remaining checks before publishing changes.
