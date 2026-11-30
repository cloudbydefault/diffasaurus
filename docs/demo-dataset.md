# Portfolio demo dataset

The fictional snapshots under [`demo/portfolio-snapshots/`](../demo/portfolio-snapshots/)
let you explore Diffasaurus **without a Microsoft 365 tenant** or live Graph access.

All identities, domains, and device names are synthetic (`@example.com`, `demo-*` IDs).

## Regenerate (optional)

```bash
python3 tools/generate_portfolio_demo_dataset.py
```

This overwrites the committed demo CSVs deterministically.

## Load the demo in the app

1. Install or run Diffasaurus from source (`python3 run.py`).
2. Open **Settings** (report source) and choose **Local folder**.
3. Set the path to the absolute path of `demo/portfolio-snapshots/` in your clone.
4. Wait for entity indexing to finish when you open **Entity History** or **Point-in-Time**.

Validate locally (optional):

```bash
python3 tools/validate_portfolio_demo.py
```

## Suggested walkthrough

| Goal | Where to go | What to try |
|------|-------------|-------------|
| **Recent Changes** | Recent Changes | 7- or 30-day window; expect user property and group membership movement |
| **Compare snapshots** | Compare | `Entra_Users_Properties`; baseline 1 Jun, latest 1 Jul |
| **Entity History** | Entity History | Search `smith` or `alpha.smith@example.com`; select **Alpha Smith** |
| **Point-in-Time** | Point-in-Time | Same entity; target **1 Jul 2026**; **Reconstruct** |
| **Snapshot Explorer** | Fossil library → open CSV | Filter/export on user or group files |
| **Device / mailbox** | Entity History (type **device** or **shared mailbox**) | `DEMO-LAPTOP-001` or `shared.finance@example.com` |

Configuration Policy semantic comparison uses rich snapshot bundles; the demo set
focuses on CSV families above. See configuration policy acceptance tests and
[`tests/fixtures/configuration_policy_comparison.py`](../tests/fixtures/configuration_policy_comparison.py)
for bundle-shaped fixtures used in development.