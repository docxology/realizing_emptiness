# Testing

CI runs release-manifest validation, the pytest suite with coverage, documentation and inventory contract checks, and manuscript validation.

Run the local test checks with:

```bash
uv run --frozen pytest tests/ --cov=src --cov-fail-under=90
```

Keep tests deterministic, offline, and based on real files or crafted temporary fixtures.
