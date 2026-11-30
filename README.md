# Diffasaurus

[![Tests](https://github.com/cloudbydefault/diffasaurus/actions/workflows/tests.yml/badge.svg)](https://github.com/cloudbydefault/diffasaurus/actions/workflows/tests.yml)

> Your tenant has a past. Dig it up.

Diffasaurus is a **local, read-only Microsoft 365 historical investigation
workbench** for administrators and engineers who work with **Entra ID, Intune,
Exchange, and Intune Configuration Policies**. It analyzes **dated CSV
snapshots** (and policy bundle exports) collected over time—on disk, OneDrive, or
SharePoint-synced folders—to answer what changed, who existed when, and what was
known on a chosen date. There is no cloud backend; exploration does not modify
the tenant.

**Technical stack:** Python 3.11+, PyQt6 desktop UI, derived SQLite entity index,
PowerShell 7 report collectors (Microsoft Graph / Exchange), PyInstaller
packaging.

Docs: [CHANGELOG](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) ·
[Security](SECURITY.md) · [Demo dataset](docs/demo-dataset.md) ·
[License (GPL-3.0-only)](LICENSE) · [Third-party notices](THIRD_PARTY_NOTICES.md) ·
[Licensing summary](docs/licensing-assessment.md)

## Try without a tenant

Use the fictional snapshot set in [`demo/portfolio-snapshots/`](demo/portfolio-snapshots/).
Point the app’s report source at that folder and follow
[docs/demo-dataset.md](docs/demo-dataset.md) for Recent Changes, Entity History,
Point-in-Time, and Compare walkthroughs.

## Current preview

**Diffasaurus 0.2.0 Preview 5** is the current preview release ([CHANGELOG](CHANGELOG.md)).

| Platform | Availability |
|----------|----------------|
| **macOS (Apple silicon)** | Pre-release DMG on [GitHub Releases](https://github.com/cloudbydefault/diffasaurus/releases) |
| **Windows (x64)** | Portable ZIP built on version tags via GitHub Actions; attach to Releases as needed |

Preview builds are **ad-hoc signed** and **not notarized** unless built with a
Developer ID identity.

**macOS updates:** Preview 5 embeds Sparkle. Preview 4 users install Preview 5
manually; later previews can update from **Diffasaurus → Check for Updates…**
after the preview appcast is published to GitHub Pages. Until then, production
feed checks may return **404**—that is expected and not an application defect
(see [macOS updater](docs/macos-updater.md)).

## How Diffasaurus gets its history

Diffasaurus is an investigation engine, not a historical Microsoft 365 API. It
does not query the tenant today and reconstruct the past from current state.
Historical answers come from **dated snapshots collected at that time** and
stored in the active report source.

Missing collections are missing evidence. Diffasaurus does not invent an
unchanged state when no snapshot exists for a period.

```
Microsoft 365 / Entra / Intune / Exchange
        ↓
scheduled or on-demand collectors
        ↓
dated snapshots
        ↓
SharePoint / OneDrive / local report source
        ↓
Diffasaurus
        ↓
historical investigation
```

**Collection modes**

1. **Generate reports** inside Diffasaurus (on-demand PowerShell exporters)
2. **Scheduled Azure Automation runbooks** (recommended for continuous history)
3. **Compatible exports** copied into the active report source

For useful long-term history, schedule recurring collection rather than relying
on one-off exports alone. See [Collection architecture](docs/collection-architecture.md)
and [Azure Automation collectors](collectors/azure-automation/README.md).

![Diffasaurus Dig site](docs/diffasaurus-dig-site.png)

*README screenshots are **authentic Diffasaurus captures** using an **extended
fictional demonstration** report source (synthetic CSVs, typically hundreds of
files). That set is **not** the lightweight
[`demo/portfolio-snapshots`](demo/portfolio-snapshots) pack used in
[Try without a tenant](#try-without-a-tenant)—use the demo folder for the
documented seven-file walkthrough.*

### At a glance

- Historical tenant charts across dated snapshots
- Recent-change detection across report families
- Snapshot comparison with field-level diffs
- Entity history for users, devices, and shared mailboxes
- Fast, flexible entity search across display names and aliases
- Point-in-Time reconstruction at a selected date
- Snapshot Explorer dashboards, including user-created **My dashboards**
- Filtered and selected CSV export from Snapshot Explorer
- macOS in-app update support (Sparkle preview channel)
- Semantic Intune Configuration Policy history, settings, assignments, and diffs
- Local, read-only analysis—no database server required

## What administrators can answer

- What changed since the last collections?
- What did this user, device, or shared mailbox look like on a selected date?
- Which roles, groups, access packages, and authentication methods did the user have?
- Which Intune managed devices were associated with the user?
- Did a historical Windows device have a matching Autopilot record?
- Which CSV snapshot and field supports a value on screen?

![Diffasaurus Recent Changes](docs/diffasaurus-recent-changes.png)

*Recent Changes compares snapshots inside a selected look-back window against an
earlier baseline in the same fictional demonstration source.*

## Core workflows

**Recent Changes** — Movement across supported families for 24 hours through 30 days; summary cards and per-family detail, with links into Compare.

**Entity History** — Search users, devices, or shared mailboxes by any name
token—not only the start of the display name. UPNs, SMTP addresses, device
names, serial numbers, and historical aliases remain searchable; multiple tokens
can be entered in any order. Autocomplete shows one result per canonical entity;
selecting a suggestion loads the entity immediately. Review changes across
snapshots and open **View at date** for Point-in-Time.

**Point-in-Time** — See below.

**Dig site** — Chart supported metrics per report family; optional week/month aggregation and schema-change markers.

**Compare snapshots** — Added, removed, changed, and stable rows between two dated exports, with CSV export.

![Compare snapshots](docs/diffasaurus-compare-snapshots.png)

*Compare uses paired dated exports from the same fictional demonstration source.*

**Snapshot explorer** — Open any snapshot as a sortable, searchable table with
multi-column filters; large files load in the background. **Export view** and
**Export selection** write the current filtered table or selected rows to CSV.
Built-in dashboards and **My dashboards** save reusable filtered views; import
and export dashboard definitions where supported.

**Run health** — Weekday collection evidence for the last ten business days; a missing CSV means no observed output, not proof about an external scheduler.

![Diffasaurus Run Health](docs/diffasaurus-run-health.png)

*Run Health tracks weekday collection evidence across report families in the
fictional demonstration source.*

**Fossil library** — Searchable list of snapshot files in the active report source.

**Configuration policies** — Dedicated Intune policy investigation from rich Phase 0
snapshot bundles (settings, assignments, coverage, and semantic history). Generate
reports can run the Configuration Policy exporter; it writes both an anchor CSV and
a compatible bundle directory. Recent Changes, Compare, Dig site, Fossil Library,
and Snapshot Explorer use semantic policy comparison—not generic CSV row diff—for
`Intune_ConfigurationPolicies`. Legacy pre-bundle exports are detected but not
automatically upgraded or trusted. Investigation is read-only; no live Graph calls.

## Point-in-Time

Select an entity and target date, then **Reconstruct**. Selecting an
autocomplete result commits the entity immediately—no extra Enter key is
required before reconstruction. Diffasaurus uses the latest snapshot **at or
before** that moment for each report family—never future exports. Missing
coverage is shown as missing evidence, not as a confirmed zero. **Show source
details** lists the CSV path, capture time, gap to your target, raw fields, and
reconstruction diagnostics.

**Users** receive an identity card with identity and organization; authentication
and activity; **managed devices** (compliance, hardware, ownership, expandable
details); historical **Autopilot** enrichment for applicable Windows devices;
roles; groups; and access packages. macOS, iOS, Cloud PCs, and virtual machines
identified in managed-device exports are not treated as missing Autopilot
registrations. Devices and shared mailboxes use layouts appropriate to those
entity types.

## macOS updates

Packaged macOS builds include Sparkle for the preview update channel. Use
**Diffasaurus → Check for Updates…** to look for a newer preview release.
Update archives are EdDSA-verified before extraction. When an update installs,
Diffasaurus quits, replaces itself, relaunches, and restores minimal session
state. Settings, report sources, dashboards, and other data live outside the
`.app` bundle and remain intact. Managed deployments can disable self-update in
settings.

**Current limitation:** the production preview feed URL is not yet live on GitHub
Pages; in-app checks may fail with HTTP 404 until maintainers publish
`appcast-preview.xml`. See [macOS updater](docs/macos-updater.md) for release and
feed setup.

## How it works

1. **Generate or collect** dated snapshots (PowerShell scripts via **Generate
   reports**, scheduled automation runbooks, or copy exports into a folder).
2. **Select the report source** folder in the app (local, OneDrive, or
   SharePoint-synced).
3. **Investigate** charts, recent changes, entity history, and Point-in-Time
   locally.

**Historical source of truth**

- **Standard report families** — dated CSV files are the authoritative evidence.
- **Intune Configuration Policies** — the rich Policy Snapshot Bundle is the
  semantic source of truth; its top-level anchor CSV supports discovery and
  scheduling evidence only.

Diffasaurus builds derived local SQLite indexes and caches
(`config/entity_index/` and related paths) for responsiveness. These are
rebuildable from the snapshot artifacts—not authoritative history. Filename
timestamps follow patterns such as
`Entra_Users_Properties_20260610-041113.csv`.

## Generate reports

**Generate reports** runs PowerShell 7 scripts against Microsoft Graph,
Exchange Online, and other services as required per script. **Manage runtimes**
and **Modules & console** provide isolated module environments per selected
`pwsh`. **Select missing** can rerun absent expected snapshots into the active
folder.

## Run from source

Python 3.11+ and PowerShell 7 recommended.

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 run.py
```

On Windows: `.venv\Scripts\activate`

## Build

```bash
python3 -m pip install -r requirements-build.txt
pyinstaller --clean Diffasaurus.spec
```

Windows: `./scripts/build_windows.ps1` → `release/Diffasaurus-<version>-Windows-x64.zip`

macOS: `scripts/build_macos.sh` → `release/Diffasaurus-<version>-macOS-arm64.dmg`

Updater-enabled macOS release builds require the Sparkle public key at build
time (`DIFFASAURUS_SPARKLE_PUBLIC_ED_KEY`); see
[macOS updater](docs/macos-updater.md).

Packaged apps store settings, caches, reports, and runtimes under the platform
application data location—not inside the bundle. Optional signing:
`DIFFASAURUS_SIGN_IDENTITY` and `DIFFASAURUS_NOTARY_PROFILE` for notarized macOS
builds.

## Privacy

Do not commit tenant CSVs, settings, caches, indexes, auth material, runtimes, or
identifiable screenshots. `.gitignore` excludes common paths (`reports/*.csv`,
`config/entity_index/`, `config/settings.json`, caches, `pwsh/`, `psmodules/`)
but is not a complete safety net—review before pushing.

## Project status

Diffasaurus is currently distributed as preview software. Core historical
investigation workflows are implemented; development continues around
reliability, report coverage, packaging, and user experience.

## License and distribution

Diffasaurus is **free software** under the [GNU General Public License v3.0
only](LICENSE) (SPDX: `GPL-3.0-only`). Copyright (C) 2025–2026 cloudbydefault.

Prebuilt **macOS DMG** and **Windows ZIP** previews are combined works that
include **PyQt6** (GPL-3.0-only; **Qt** libraries in `PyQt6-Qt6` under LGPL-3.0)
and other components in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

When binaries are downloaded from GitHub Releases, **GPLv3 §6(d)** requires
**equivalent access** to **complete corresponding source** (not only a public Git
tree if build inputs are incomplete). Six preview releases were published before
in-repository license files existed; see **Existing downloadable preview releases**
in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## Test

```bash
python3 tools/run_unittests_isolated.py
```

Qt-heavy test modules run in separate Python processes to avoid cross-module
state accumulation.

Contributor checks:

```bash
git diff --check
python3 -m compileall diffasaurus tests tools run.py
```
