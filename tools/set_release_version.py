"""We assign CI versions without changing committed source versions."""

from __future__ import annotations

import os
import re
import subprocess
import tomllib
from pathlib import Path

from packaging.version import Version

ROOT = Path(__file__).resolve().parents[1]


def release_version(
    ref: str, run_number: int, base: str, reachable_tags: list[str]
) -> str:
    """We resolve stable tags or unique development versions for main pushes.

    Args:
        ref: Full GitHub branch or tag reference.
        run_number: Monotonically increasing workflow run number.
        base: Minimum release base from committed project metadata.
        reachable_tags: Stable version tags reachable from this commit.

    Returns:
        A normalized Python package version.

    Raises:
        ValueError: The tag format or workflow number is invalid.

    Notes:
        After a stable release, development builds target the next patch.
        Rerunning a published run retains its immutable version. A new push
        or manual dispatch creates a new run number and development version.
    """
    if ref.startswith("refs/tags/"):
        tag = ref.removeprefix("refs/tags/")
        if not re.fullmatch(r"v\d+\.\d+\.\d+", tag):
            raise ValueError("Stable tags must use vMAJOR.MINOR.PATCH.")
        return str(Version(tag[1:]))
    if run_number < 1:
        raise ValueError("Workflow run number must be positive.")
    next_base = Version(Version(base).base_version)
    stable = [
        Version(tag[1:])
        for tag in reachable_tags
        if re.fullmatch(r"v\d+\.\d+\.\d+", tag)
    ]
    if stable:
        latest = max(stable)
        next_base = max(
            next_base,
            Version(f"{latest.major}.{latest.minor}.{latest.micro + 1}"),
        )
    return f"{next_base}.dev{run_number}"


def main() -> None:
    """We update build-copy metadata and runtime version consistently.

    Returns:
        None. We update two build-copy files and export the CI version.
    """
    metadata_path = ROOT / "pyproject.toml"
    text = metadata_path.read_text()
    base = tomllib.loads(text)["project"]["version"]
    tags = subprocess.check_output(
        ["git", "tag", "--merged", "HEAD"], cwd=ROOT, text=True
    ).splitlines()
    version = release_version(
        os.environ.get("GITHUB_REF", "refs/heads/main"),
        int(os.environ["GITHUB_RUN_NUMBER"]),
        base,
        tags,
    )
    metadata_path.write_text(
        re.sub(
            r'^version = ".*"$',
            f'version = "{version}"',
            text,
            count=1,
            flags=re.MULTILINE,
        )
    )
    runtime_path = ROOT / "src/meditation_eeg_kit/__init__.py"
    runtime_path.write_text(
        re.sub(
            r'^__version__ = ".*"$',
            f'__version__ = "{version}"',
            runtime_path.read_text(),
            count=1,
            flags=re.MULTILINE,
        )
    )
    if os.environ.get("GITHUB_ENV"):
        with Path(os.environ["GITHUB_ENV"]).open("a") as handle:
            handle.write(f"PACKAGE_VERSION={version}\n")
    print(version)


if __name__ == "__main__":
    main()
