"""We provide the initial package command-line entry point."""

import argparse

from . import __version__


def main() -> None:
    """We display package version or scaffold help.

    Returns:
        None. We write command-line help or the installed version.
    """
    parser = argparse.ArgumentParser(description="ds001787 prepared EEG kit")
    parser.add_argument("--version", action="version", version=__version__)
    parser.parse_args()
    parser.print_help()
