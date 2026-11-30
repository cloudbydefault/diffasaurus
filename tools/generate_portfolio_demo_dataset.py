#!/usr/bin/env python3
"""Generate a small fictional report-source tree for portfolio demos (no tenant required)."""

from __future__ import annotations

import argparse
import sys
from datetime import datetime
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from tests.fixtures.entity_index_generator import write_report

DEMO_ROOT = _ROOT / "demo" / "portfolio-snapshots"

USER_ALPHA = {
    "Id": "demo-user-alpha",
    "UPN": "alpha.smith@example.com",
    "DisplayName": "Alpha Smith",
    "Department": "Finance",
    "JobTitle": "Analyst",
    "Mail": "alpha.smith@example.com",
}

USER_BETA = {
    "Id": "demo-user-beta",
    "UPN": "beta.jones@example.com",
    "DisplayName": "Beta Jones",
    "Department": "Engineering",
    "JobTitle": "Engineer",
    "Mail": "beta.jones@example.com",
}


def _stamp(year: int, month: int, day: int, hour: int = 1) -> str:
    return datetime(year, month, day, hour, 0, 0).strftime("%Y%m%d-%H%M%S")


def generate_demo_dataset(target: Path) -> list[Path]:
    target.mkdir(parents=True, exist_ok=True)
    paths: list[Path] = []

    june1 = _stamp(2026, 6, 1)
    june15 = _stamp(2026, 6, 15)
    july1 = _stamp(2026, 7, 1)

    path = target / f"Entra_Users_Properties_{june1}.csv"
    write_report(
        path,
        [
            dict(USER_ALPHA),
            dict(USER_BETA, Department="Engineering"),
        ],
    )
    paths.append(path)

    path = target / f"Entra_Users_Properties_{june15}.csv"
    write_report(
        path,
        [
            dict(USER_ALPHA, Department="Operations", JobTitle="Senior Analyst"),
            dict(USER_BETA),
            {
                "Id": "demo-user-gamma",
                "UPN": "gamma.lee@example.com",
                "DisplayName": "Gamma Lee",
                "Department": "Finance",
                "JobTitle": "Contractor",
                "Mail": "gamma.lee@example.com",
            },
        ],
    )
    paths.append(path)

    path = target / f"Entra_Users_Properties_{july1}.csv"
    write_report(
        path,
        [
            dict(USER_ALPHA, Department="Operations", JobTitle="Lead Analyst"),
            dict(USER_BETA, JobTitle="Senior Engineer"),
            {
                "Id": "demo-user-gamma",
                "UPN": "gamma.lee@example.com",
                "DisplayName": "Gamma Lee",
                "Department": "Finance",
                "JobTitle": "Analyst",
                "Mail": "gamma.lee@example.com",
            },
        ],
    )
    paths.append(path)

    path = target / f"Entra_Group_User_Memberships_{june1}.csv"
    write_report(
        path,
        [
            {
                "UserId": "demo-user-alpha",
                "UserPrincipalName": "alpha.smith@example.com",
                "DisplayName": "Alpha Smith",
                "GroupId": "demo-group-finance",
                "GroupDisplayName": "Finance Readers",
            },
        ],
    )
    paths.append(path)

    path = target / f"Entra_Group_User_Memberships_{july1}.csv"
    write_report(
        path,
        [
            {
                "UserId": "demo-user-alpha",
                "UserPrincipalName": "alpha.smith@example.com",
                "DisplayName": "Alpha Smith",
                "GroupId": "demo-group-finance",
                "GroupDisplayName": "Finance Readers",
            },
            {
                "UserId": "demo-user-beta",
                "UserPrincipalName": "beta.jones@example.com",
                "DisplayName": "Beta Jones",
                "GroupId": "demo-group-eng",
                "GroupDisplayName": "Engineering",
            },
        ],
    )
    paths.append(path)

    path = target / f"Intune_ManagedDevices_Compliance_{july1}.csv"
    write_report(
        path,
        [
            {
                "AzureADDeviceId": "demo-device-aad-001",
                "ManagedDeviceId": "demo-md-001",
                "DeviceName": "DEMO-LAPTOP-001",
                "SerialNumber": "SN-DEMO-001",
                "ComplianceState": "Compliant",
                "UserPrincipalName": "beta.jones@example.com",
            }
        ],
    )
    paths.append(path)

    path = target / f"Exchange_SharedMailboxes_{july1}.csv"
    write_report(
        path,
        [
            {
                "DisplayName": "Shared Finance",
                "PrimarySmtpAddress": "shared.finance@example.com",
                "Alias": "sharedfinance",
                "ExternalDirectoryObjectId": "demo-mbx-finance",
                "HasForwarding": "False",
                "ForwardingSmtpAddress": "",
            }
        ],
    )
    paths.append(path)

    return paths


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=DEMO_ROOT,
        help=f"Output directory (default: {DEMO_ROOT})",
    )
    args = parser.parse_args()
    paths = generate_demo_dataset(args.output.resolve())
    print(f"Wrote {len(paths)} snapshot files under {args.output}")
    for path in paths:
        print(f"  {path.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())