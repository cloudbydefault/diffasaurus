#!/usr/bin/env python3
"""Validate the portfolio demo snapshot tree (no tenant required)."""

from __future__ import annotations

import os
import sys
import tempfile
from datetime import datetime, timedelta
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from diffasaurus.core.entity.index_paths import entity_index_path
from diffasaurus.core.entity.index_repository import EntityIndexRepository
from diffasaurus.core.entity.index_sync import run_sync
from diffasaurus.core.entity.types import CanonicalEntityKey
from diffasaurus.core.report_history import (
    aggregate_recent_changes,
    compare_snapshots,
    scan_report_history,
)

DEMO = _ROOT / "demo" / "portfolio-snapshots"
EXPECTED_CSV = 7


def main() -> int:
    if not DEMO.is_dir():
        print(f"Missing demo folder: {DEMO}", file=sys.stderr)
        return 1

    csv_files = sorted(DEMO.glob("*.csv"))
    if len(csv_files) != EXPECTED_CSV:
        print(f"Expected {EXPECTED_CSV} CSV files, found {len(csv_files)}", file=sys.stderr)
        return 1

    families = scan_report_history(DEMO)
    required = {
        "Entra_Users_Properties",
        "Entra_Group_User_Memberships",
        "Intune_ManagedDevices_Compliance",
        "Exchange_SharedMailboxes",
    }
    missing = required - set(families)
    if missing:
        print(f"Unrecognized or missing families: {sorted(missing)}", file=sys.stderr)
        return 1

    users = families["Entra_Users_Properties"]
    if len(users) < 3:
        print("Need at least 3 user property snapshots for compare/history", file=sys.stderr)
        return 1

    baseline, latest = sorted(users, key=lambda item: item.captured_at)[:1][0], sorted(
        users, key=lambda item: item.captured_at
    )[-1]
    compare = compare_snapshots(baseline, latest, "Id", "Entra_Users_Properties")
    if compare.total_changes <= 0 and compare.added + compare.removed + compare.stable <= 0:
        print("Compare returned no movement (unexpected)", file=sys.stderr)
        return 1

    report = aggregate_recent_changes(
        families,
        timedelta(days=30),
        reference=datetime(2026, 7, 15, 12, 0, 0),
        report_dir=DEMO,
    )
    if not any(item.status == "changed" for item in report.families):
        print("Recent changes: no families marked changed (unexpected)", file=sys.stderr)
        return 1

    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        for csv in csv_files:
            target = root / csv.name
            target.write_text(csv.read_text(encoding="utf-8-sig"), encoding="utf-8-sig")
        os.environ["DIFFASAURUS_ENTITY_INDEX_DB"] = str(entity_index_path(root))
        run_sync(root, cold=True)
        os.environ.pop("DIFFASAURUS_ENTITY_INDEX_DB", None)
        repo = EntityIndexRepository.open(root)
        assert repo is not None
        try:
            search = repo.search("smith", "user")
            if len(search.matches) != 1:
                print(f"Entity search expected 1 user, got {len(search.matches)}", file=sys.stderr)
                return 1
            if search.matches[0].key != CanonicalEntityKey("user", "demo-user-alpha"):
                print("Entity search did not resolve demo-user-alpha", file=sys.stderr)
                return 1
            target = datetime(2026, 7, 1, 12, 0, 0)
            state = repo.reconstruct_state(search.matches[0].key, target)
            if not state.coverage:
                print("Point-in-Time reconstruct returned no coverage", file=sys.stderr)
                return 1
        finally:
            repo.close()

    print(f"Portfolio demo OK: {len(csv_files)} files, {len(families)} families")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())