# Developer guide maintenance

Start with the [developer guide index](README.md) and the
[repository source contract](../../AGENTS.md). Check script descriptions
against the [producer entry points](../../scripts/) and test descriptions
against their selected runtime and fixtures.

Use Python 3.14, the [checkout pin](../../.python-version), for the tested
native development route. Follow the [locked setup](../running-the-chain.md#setup)
and the [producer sequence](../running-the-chain.md#run-the-full-chain) for
reproducible numerical evidence. Run the [release manifest check](../../scripts/check_release_manifest.py)
before regenerating artifacts.

Use the [pinned reader workflow](../running-the-chain.md#render-and-manual-qa)
to render retained release inputs in a dedicated checkout. Record the source
revision, runtime, and checks for the evidence actually used. Keep developer
descriptions within the [finite-surrogate claim boundaries](../validation-contract.md).
