#!/usr/bin/env python3
"""Capture README portfolio screenshots from the synthetic demo dataset (maintainer tool)."""

from __future__ import annotations

import os
import sys
import tempfile
from datetime import datetime, timedelta
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from PyQt6.QtGui import QGuiApplication
from PyQt6.QtWidgets import QApplication

from diffasaurus.core.entity.index_paths import entity_index_path
from diffasaurus.core.entity.index_repository import EntityIndexRepository
from diffasaurus.core.entity.index_sync import run_sync
from diffasaurus.core.report_history import aggregate_recent_changes, scan_report_history
from diffasaurus.ui.entity_history import EntityHistoryPage
from diffasaurus.ui.point_in_time import PointInTimePage
from diffasaurus.ui.recent_changes import RecentChangesPage

DEMO = _ROOT / "demo" / "portfolio-snapshots"
DOCS = _ROOT / "docs"


def _build_repo(root: Path) -> EntityIndexRepository:
    db = root / ".portfolio-index.sqlite3"
    os.environ["DIFFASAURUS_ENTITY_INDEX_DB"] = str(db)
    run_sync(root, cold=True)
    os.environ.pop("DIFFASAURUS_ENTITY_INDEX_DB", None)
    repo = EntityIndexRepository.open(root, db_path=db)
    assert repo is not None
    return repo


def _save(widget, path: Path) -> None:
    widget.resize(1280, 820)
    widget.show()
    QApplication.processEvents()
    if not widget.grab().save(str(path), "PNG"):
        raise RuntimeError(f"Failed to write {path}")


def main() -> int:
    if not DEMO.is_dir():
        print(f"Missing {DEMO}", file=sys.stderr)
        return 1

    app = QApplication.instance() or QApplication([])
    QGuiApplication.setApplicationDisplayName("Diffasaurus")

    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        for csv in DEMO.glob("*.csv"):
            (root / csv.name).write_text(csv.read_text(encoding="utf-8-sig"), encoding="utf-8-sig")
        repo = _build_repo(root)
        try:
            record = repo.search("smith", "user").matches[0]
            target = datetime(2026, 7, 1, 12, 0, 0)
            state = repo.reconstruct_state(record.key, target)

            families = scan_report_history(root)
            report = aggregate_recent_changes(
                families,
                timedelta(days=30),
                reference=datetime(2026, 7, 15, 12, 0, 0),
                report_dir=root,
            )

            recent = RecentChangesPage()
            recent.apply_report(report)
            _save(recent, DOCS / "diffasaurus-recent-changes.png")

            history = EntityHistoryPage()
            history.set_repository(repo)
            history._select_entity(record)
            history._load_period_changes(record)
            _save(history, DOCS / "diffasaurus-entity-history.png")

            pit = PointInTimePage()
            pit.entity_selector.set_repository(repo)
            pit.entity_selector.select_record(record, query=record.display_name)
            pit.apply_state(state, record)
            _save(pit, DOCS / "diffasaurus-point-in-time.png")
        finally:
            repo.close()

    print("Wrote docs/diffasaurus-recent-changes.png")
    print("Wrote docs/diffasaurus-entity-history.png")
    print("Wrote docs/diffasaurus-point-in-time.png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())