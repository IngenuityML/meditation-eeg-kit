"""We verify immutable development and stable release version selection."""

import importlib.util
from pathlib import Path

import pytest

PATH = Path(__file__).resolve().parents[1] / "tools/set_release_version.py"
SPEC = importlib.util.spec_from_file_location("release_version", PATH)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


@pytest.mark.parametrize(
    "ref,run,base,tags,expected",
    [
        ("refs/heads/main", 7, "0.1.0.dev0", [], "0.1.0.dev7"),
        ("refs/heads/main", 9, "0.1.0.dev0", ["v0.1.0"], "0.1.1.dev9"),
        ("refs/tags/v0.1.0", 8, "0.1.0.dev0", [], "0.1.0"),
    ],
)
def test_versions(
    ref: str, run: int, base: str, tags: list[str], expected: str
) -> None:
    """We map known branch and tag cases to normalized package versions.

    Args:
        ref: GitHub source reference.
        run: Workflow run number.
        base: Committed minimum release base.
        tags: Reachable stable tags.
        expected: Required package version.

    Returns:
        None. We assert the expected immutable version.
    """
    assert MODULE.release_version(ref, run, base, tags) == expected


def test_invalid_tag() -> None:
    """We reject tag strings outside the stable release naming convention.

    Returns:
        None. We assert an invalid stable tag fails closed.
    """
    with pytest.raises(ValueError):
        MODULE.release_version("refs/tags/vlatest", 1, "0.1.0", [])
