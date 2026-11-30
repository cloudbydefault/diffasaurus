# Third-party notices

Diffasaurus combines project-authored code with components listed below. **Verify
exact versions in the environment used to build a given installer** (pins in
`requirements.txt`, `requirements-build.txt`, and `packaging/macos/sparkle.pin.json`).

## Diffasaurus

- **Copyright:** Copyright (C) 2025–2026 cloudbydefault
- **License:** [GNU General Public License v3.0 only](LICENSE) (SPDX: `GPL-3.0-only`)
- **Source:** <https://github.com/cloudbydefault/diffasaurus> (see **GPLv3 §6** below for
  what “corresponding source” requires when distributing binaries)

## Runtime dependencies (frozen application)

### Python

- **Component:** CPython embedded by PyInstaller in prebuilt macOS and Windows binaries
- **Version:** 3.11 or newer (match the interpreter used at build time)
- **License:** [Python Software Foundation License](https://docs.python.org/3/license.html)

### PyQt6, Qt bindings, and Qt libraries

Riverbank ships PyQt6 as separate PyPI packages. **Do not assume one license covers
all three:**

| Package | Role | License (default wheels) |
|---------|------|---------------------------|
| **`PyQt6`** | Python bindings to Qt | **GPL-3.0-only** (Riverbank) |
| **`PyQt6-sip`** | SIP module used by PyQt6 | **BSD-2-Clause** ([Python-SIP](https://github.com/Python-SIP/sip); PyPI `License` field) |
| **`PyQt6-Qt6`** | Prebuilt **Qt 6** libraries and plugins | **LGPL-3.0** (The Qt Company) |

- **Pinned in repo:** PyQt6 **6.11.0** (`requirements.txt`; requires `PyQt6-sip>=13.8,<14`
  and `PyQt6-Qt6>=6.11.0,<6.12.0` per PyPI). A typical resolve installs for example
  **`PyQt6-sip` 13.11.0** (`pip show PyQt6-sip` → **BSD-2-Clause**).
- **Copyright:** Riverbank Computing Ltd. (`PyQt6`); Python-SIP / Phil Thompson
  (`PyQt6-sip`); The Qt Company Ltd. (`PyQt6-Qt6` / Qt).
- **Upstream:** Riverbank [PyQt6 license](https://www.riverbankcomputing.com/static/Docs/PyQt6/introduction.html#license); Qt [LGPL-3.0](https://www.gnu.org/licenses/lgpl-3.0.html) and Qt [source offerings](https://www.qt.io/download-open-source).

Because Diffasaurus links against **GPL-3.0-only PyQt6**, prebuilt Diffasaurus
binaries are distributed as **GPL-3.0-only** combined works (unless you hold a
separate commercial PyQt license). LGPL Qt components remain subject to their own
license terms (including source-provision requirements for Qt when applicable).

## macOS-only bundled components

### Sparkle

- **Component:** Sparkle.framework (in-app updates)
- **Pinned version:** **2.9.6** (`packaging/macos/sparkle.pin.json`, SHA-256 verified at fetch)
- **Upstream:** <https://github.com/sparkle-project/Sparkle/releases/tag/2.9.6>
- **License:** MIT License — full text in upstream [LICENSE](https://github.com/sparkle-project/Sparkle/blob/2.9.6/LICENSE)

### PyObjC (build / macOS packaging)

- **Component:** `pyobjc-framework-Cocoa` (and transitive `pyobjc-*` packages when present)
- **Pinned in repo:** `pyobjc-framework-Cocoa>=10.0` (`requirements-build.txt`; resolve with `pip freeze` on the build host)
- **License:** MIT License (per upstream PyObjC)

## Build-time dependencies (not always shipped in artifacts)

### PyInstaller

- **Version:** **6.20.0** (`requirements-build.txt`)
- **License:** GNU General Public License v2 or later, with [bootloader exception](https://github.com/pyinstaller/pyinstaller/blob/v6.20.0/PyInstaller/README.rst) for generated executables

### Pillow

- **Version:** `pillow>=10` (`requirements-build.txt`)
- **License:** [HPIL License](https://github.com/python-pillow/Pillow/blob/main/LICENSE) (MIT-CMU style)

## Project-authored bundles

- **`psscripts/`** — Diffasaurus PowerShell report collectors (GPL-3.0-only, same as the project).
- **`assets/`** — Diffasaurus branding assets; distribute only as permitted by the project license and your rights in the artwork.

## Microsoft trademarks

Microsoft, Entra, Intune, Exchange, Microsoft 365, and related names are
trademarks of Microsoft Corporation. Diffasaurus is not affiliated with or
endorsed by Microsoft.

## Existing downloadable preview releases (six preview releases)

These **GitHub Releases** shipped installer binaries **before** `LICENSE` and this
file were in the repository. **Do not replace existing DMG/ZIP uploads** unless you
deliberately publish a new build.

| Tag | Role |
|-----|------|
| `v0.1.0-preview.1` | macOS preview |
| `v0.2.0-preview.1` … `v0.2.0-preview.5` | 0.2.0 preview series |

### GPLv3 §6(d) for online binaries

When object code is offered for download from a network server (GitHub Releases),
**§6(d)** requires **equivalent access** to the **complete corresponding source**
(see GPLv3 for the full definition—not only an application tarball missing build
instructions, vendored components, or exact dependency versions).

A public Git branch or tag is **helpful** but **does not by itself guarantee**
complete corresponding source (for example: Sparkle is fetched at build time from
`packaging/macos/sparkle.pin.json`; PyInstaller bundles depend on the exact build
environment). **Release-description text alone does not establish compliance.**

**Minimum engineering measures (without replacing existing installers):**

1. Publish **`LICENSE`** and **`THIRD_PARTY_NOTICES.md`** on the default branch.
2. For **each tag above**, attach a **dedicated source artifact** on the GitHub
   Release (for example `diffasaurus-<tag>-corresponding-source.tar.gz`) built from
   that tag’s commit, plus a short **REBUILD** note listing: Python version,
   `pip install -r requirements.txt -r requirements-build.txt`, Sparkle fetch script,
   and PyInstaller entrypoints used for that preview. State next to the binary
   download where to obtain that artifact (**§6(d)**).
3. **Next** installer build: embed `LICENSE` and `THIRD_PARTY_NOTICES.md` in the
   archive and repeat step 2 for the new tag.

**Still unresolved until steps 2–3:** Existing preview binaries lack in-archive
license/notices and were not accompanied by a published corresponding-source
artifact at ship time.