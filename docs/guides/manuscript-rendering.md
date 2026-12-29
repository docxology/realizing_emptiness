# Manuscript rendering

The ordered `files` list in [config.yaml](../manuscript/config.yaml) contains
the seven [composed sections](../manuscript/README.md) followed by the
references page. Methods, results, and the supplement contain analysis
tokens in the source tree. Render the hydrated copies under
`output/manuscript/` in the order given by the copied config there.

1. Check the [release manifest](../running-the-chain.md) before
   regenerating outputs. Use the [project commands](../../AGENTS.md)
   for strict composition validation and a fresh analysis.
2. For retained results, follow the [retained-variable procedure](../running-the-chain.md#render-and-manual-qa).
   It resolves tokens from `output/data/manuscript_variables.json`, rebases
   figure paths to `../figures/`, and copies the config, preamble, and
   bibliography alongside the eight sections.
3. Check the hydrated files for missing or unresolved values before rendering.
   Use the pinned Template stages for rendering and validation. When using
   retained results, pass `--skip-manuscript-hydration` to Stage 03 to preserve
   the prepared inputs.
