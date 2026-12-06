# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Read-only offline Workspace check; no host or local output writes."""
import sys

from workspace_lib import run_cli


def main(argv: list[str] | None = None) -> int:
    return run_cli("check", argv)


if __name__ == "__main__":
    sys.exit(main())
