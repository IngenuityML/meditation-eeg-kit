# Publishing

Successful pushes to main publish development releases through the
`publish.yml` workflow and PyPI Trusted Publishing. Pull requests run tests
and package checks without publishing. No permanent PyPI token is stored.

The workflow uses the GitHub environment `pypi`, restricted to main and
version tags. Tests run on Python 3.11, 3.12 and 3.13. Publication requires
successful linting, tests, distribution checks and installed-wheel checks.

Before the first stable release, versions use `0.1.0.devN`, where N is the
workflow run number. After a reachable stable tag, development builds target
the next patch version. Each new push or manual workflow dispatch gets a
new development version. A rerun retains its version. PyPI versions are
immutable, so rerunning a completed publication may fail as already uploaded.

Stable releases use tags such as `v0.1.0`. The tag must point to a commit
already on main. Push the tag to publish that stable version. Stable version
tags must use three numeric components. GitHub Releases are not required.

```sh
git tag v0.1.0
git push origin v0.1.0
```

The workflow changes version metadata only inside its build checkout. It
does not generate source commits or push version changes back into main.

Students can opt into development builds with:

```sh
python -m pip install --pre meditation-eeg-kit
```

The development package remains a scaffold with a prepared-table loader.
Publishing it does not imply that raw EEG preprocessing has been ported.
Package source is MIT licensed. Dataset attribution remains separate.
