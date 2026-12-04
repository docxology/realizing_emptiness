# Script entry points

Run commands from the repository root after the [locked Python setup](../docs/running-the-chain.md#setup).

## Check a checkout

Check the release manifest before running producers that write to `output/`. The documentation and strict composition checks also run without regenerating the outputs.

```bash
uv run python scripts/check_release_manifest.py
uv run python scripts/check_documentation_contract.py --check
uv run python scripts/compose_manuscript.py --validate-only --strict
```

## Choose a workflow

| Goal | Entry point |
| --- | --- |
| Check model declarations | [`generate_gnn_models.py`](generate_gnn_models.py) admits the checked-in models through the pinned GNN parser and writes the model audit. See [GNN modeling](../docs/gnn-modeling.md). |
| Regenerate analysis artifacts | [`run_full_chain.py`](run_full_chain.py) runs the ordered producers. See the [chain inputs and output layout](../docs/running-the-chain.md#run-the-full-chain) before starting it. |
| Build the manuscript PDF, HTML, or EPUB | Use the [pinned Template recipe](../docs/running-the-chain.md#render-and-manual-qa). The [manuscript guide](../docs/manuscript/README.md) identifies the authored fragments. |

See the [developer script inventory](../docs/developer/scripts.md) for individual producers and [folder guidance](AGENTS.md) before changing an entry point.
