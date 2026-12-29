import json
import shutil

import pytest
import yaml

from formalism.compose import compose
from gates.manuscript import build_figure_placement_audit
from gates.manuscript_variables import hydrate_manuscript


@pytest.fixture
def manuscript_tree(pytestconfig, tmp_path):
    root = pytestconfig.realizing_emptiness_root
    shutil.copytree(root / "docs/manuscript", tmp_path / "docs/manuscript")
    shutil.copyfile(root / "figures.yaml", tmp_path / "figures.yaml")
    (tmp_path / "output").symlink_to(root / "output", target_is_directory=True)
    return tmp_path


def test_strict_composition_rejects_unselected_fragments_without_writing(manuscript_tree):
    root = manuscript_tree
    before = {path: path.read_bytes() for path in (root / "docs/manuscript").glob("0*.md")}
    assert compose(root, validate_only=True, strict=True)["ok"]
    fragment = root / "docs/manuscript/sections/supplement/unselected.md"
    fragment.write_text("An unselected manuscript fragment.\n", encoding="utf-8")
    with pytest.raises(SystemExit, match="unselected fragment"):
        compose(root, validate_only=True, strict=True)
    assert all(path.read_bytes() == content for path, content in before.items())


@pytest.mark.parametrize("fault", ["omit", "reorder", "duplicate", "missing", "malformed"])
def test_strict_composition_requires_complete_render_order(manuscript_tree, fault):
    path = manuscript_tree / "docs/manuscript/config.yaml"
    config = yaml.safe_load(path.read_text(encoding="utf-8"))
    files = config["files"]
    if fault == "omit":
        files.remove("02_methods.md")
    elif fault == "reorder":
        files[2], files[3] = files[3], files[2]
    elif fault == "duplicate":
        files.insert(2, "02_methods.md")
    elif fault == "missing":
        del config["files"]
    damaged = "files: [" if fault == "malformed" else yaml.safe_dump(config)
    path.write_text(damaged, encoding="utf-8")
    with pytest.raises(SystemExit, match="config.yaml"):
        compose(manuscript_tree, validate_only=True, strict=True)
    assert path.read_text(encoding="utf-8") == damaged


def test_strict_composition_requires_nonempty_references(manuscript_tree):
    (manuscript_tree / "docs/manuscript/99_references.md").write_text("  ", encoding="utf-8")
    with pytest.raises(SystemExit, match="99_references.md"):
        compose(manuscript_tree, validate_only=True, strict=True)


def test_complete_render_inputs_use_saved_variables(pytestconfig, tmp_path):
    root = pytestconfig.realizing_emptiness_root
    # Use a private output directory, independent of the read-only fixture's symlink.
    source = tmp_path / "docs/manuscript"
    shutil.copytree(root / "docs/manuscript", source)
    variables = json.loads((root / "output/data/manuscript_variables.json").read_text(encoding="utf-8"))
    hydrate_manuscript(tmp_path, variables)
    hydrated = tmp_path / "output/manuscript"
    saved = root / "output/manuscript"
    assert (hydrated / "config.yaml").read_bytes() == (source / "config.yaml").read_bytes()
    assert (saved / "config.yaml").read_bytes() == (hydrated / "config.yaml").read_bytes()
    files = yaml.safe_load((hydrated / "config.yaml").read_text(encoding="utf-8"))["files"]
    manifest = yaml.safe_load((source / "sheaf/manifest.yaml").read_text(encoding="utf-8"))
    assert files == [section["output"] for section in manifest["sections"]] + ["99_references.md"]
    assert {"02_methods.md", "03_results.md", "06_supplement.md"} <= set(files)
    for name in files:
        text = (hydrated / name).read_text(encoding="utf-8")
        assert text.strip() and "{{" not in text and "<<" not in text
        assert text == (saved / name).read_text(encoding="utf-8")
        assert "../../output/figures/" not in text
    for name, key in (("02_methods.md", "STOCHASTIC_ROW_COUNT"),
                      ("03_results.md", "BMR_ROW_COUNT"),
                      ("06_supplement.md", "VALIDATION_TOTAL_COUNT")):
        assert "{{" + key + "}}" in (source / name).read_text(encoding="utf-8")
        assert str(variables[key]) in (hydrated / name).read_text(encoding="utf-8")


def test_figure_placement_requires_registered_images(manuscript_tree):
    root = manuscript_tree
    assert build_figure_placement_audit(root)["ok"]
    target = root / "docs/manuscript/02_methods.md"
    target.write_text(target.read_text(encoding="utf-8") +
                      "\n![Unregistered](../../output/figures/unregistered.png)\n", encoding="utf-8")
    failed = build_figure_placement_audit(root)
    assert failed["ok"] is False
    assert failed["controls"]["all_embedded_figures_registered"] is False
    assert failed["unregistered_figure_paths"] == ["../../output/figures/unregistered.png"]
