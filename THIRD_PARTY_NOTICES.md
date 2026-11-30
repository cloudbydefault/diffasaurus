# Third-party notices

Diffasaurus combines project-authored code with components listed below. **Verify
exact versions in the environment used to build a given installer** (pins in
`requirements.txt`, `requirements-build.txt`, and `packaging/macos/sparkle.pin.json`).

## Diffasaurus

- **Copyright:** Copyright (C) 2025–2026 cloudbydefault
- **License:** [GNU General Public License v3.0 only](LICENSE) (SPDX: `GPL-3.0-only`)
- **Source:** <https://github.com/cloudbydefault/diffasaurus> (corresponding source for a tagged release is the Git commit for that tag)

## Runtime dependencies (frozen application)

### Python

- **Component:** CPython embedded by PyInstaller in prebuilt macOS and Windows binaries
- **Version:** 3.11 or newer (match the interpreter used at build time)
- **License:** [Python Software Foundation License](https://docs.python.org/3/license.html)

### PyQt6 and Qt

- **Components:** `PyQt6`, `PyQt6-Qt6`, `PyQt6-sip`
- **Pinned in repo:** PyQt6 **6.11.0** (`requirements.txt`)
- **Copyright:** Riverbank Computing Ltd. and The Qt Company Ltd.
- **License:** **GNU General Public License v3.0 only** for PyQt6 and the linked Qt libraries in default wheels (see Riverbank [PyQt license](https://www.riverbankcomputing.com/static/Docs/PyQt6/introduction.html#license))
- **Source:** PyPI distributions and Qt sources per Riverbank/Qt source-offer requirements for GPL distribution

PyQt6 is the reason prebuilt Diffasaurus binaries are treated as **GPL-3.0-only**
combined works unless a separate commercial PyQt license is held.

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

## Existing downloadable preview releases (minimum compliance steps)

Preview **0.2.0-preview.1** through **0.2.0-preview.5** DMG/ZIP assets on GitHub
were published **before** this repository carried `LICENSE` and this notice file.
**Do not re-upload or alter those binaries** as part of portfolio preparation unless
you deliberately choose a new release build.

**Minimum steps without replacing artifacts:**

1. Merge **`LICENSE`** and **`THIRD_PARTY_NOTICES.md`** to the default branch and
   tag future work from that commit.
2. Edit each **GitHub Release description** (metadata only) to state:
   - Software is offered under **GPL-3.0-only** as of commit/date X.
   - **Corresponding source** for tag `v…` is the Git tree at that tag on GitHub.
   - **Third-party** components include PyQt6 (GPL-3.0-only), PyInstaller-produced
     bundles, and on macOS Sparkle 2.9.6 (MIT); see `THIRD_PARTY_NOTICES.md` on
     `main`.
3. **Next** installer build (when you choose to cut one): copy `LICENSE` and
   `THIRD_PARTY_NOTICES.md` into the app bundle / ZIP root and mention licenses in
   release notes.
4. **Redistributors** of existing preview binaries should treat downloads as
   GPL-covered combined works with PyQt6 once project license files are public;
   source is satisfied by the public GitHub repository for the matching tag where
   available, or the written source offer in GPLv3 section 6 if you add one in
   release notes.

**Unresolved without a new release:** Preview DMGs/ZIPs still lack embedded
`LICENSE` / third-party files inside the archive; metadata and repository publication
are the practical remedy until the next build.