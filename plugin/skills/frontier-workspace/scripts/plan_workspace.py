# Copyright (c) 2026 Urs Rüegg
# SPDX-License-Identifier: MIT
"""Plan an offline Workspace using explicit inputs and two fresh local targets."""
import sys

from workspace_lib import run_cli


def main(argv: list[str] | None = None) -> int:
    return run_cli("plan", argv)


if __name__ == "__main__":
    sys.exit(main())
