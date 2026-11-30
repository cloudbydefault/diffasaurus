# Licensing (summary)

Diffasaurus is licensed under **GNU General Public License v3.0 only**
(SPDX: `GPL-3.0-only`). See [`LICENSE`](../LICENSE) and
[`THIRD_PARTY_NOTICES.md`](../THIRD_PARTY_NOTICES.md). This document is an
engineering summary, not legal advice.

## Decision

The project maintainer licenses Diffasaurus application source under **GPL-3.0-only**,
consistent with distributing binaries that link **PyQt6** under Riverbank’s default
GPL terms.

## Stack and licenses (pins as of repository metadata)

| Component | Pin / reference | License |
|-----------|-----------------|---------|
| PyQt6 | 6.11.0 (`requirements.txt`) | GPL-3.0-only |
| Python | ≥3.11 (`pyproject.toml`) | PSF License |
| PyInstaller | 6.20.0 (`requirements-build.txt`) | GPL-2.0-or-later (+ bootloader exception) |
| Sparkle (macOS) | 2.9.6 (`packaging/macos/sparkle.pin.json`) | MIT |
| PyObjC (macOS build) | ≥10 (`requirements-build.txt`) | MIT |
| Pillow (build) | ≥10 (`requirements-build.txt`) | HPIL |

Run `pip freeze` on the **exact** build virtualenv before shipping installers and
align `THIRD_PARTY_NOTICES.md` if versions differ from pins.

## Bundled content

- **`psscripts/`** — GPLv3, same as the project.
- **`assets/`** — confirm you hold distribution rights for icon artwork.
- **Screenshots in `docs/`** — generated from the synthetic demo (`demo/portfolio-snapshots/`).

## Existing preview binaries on GitHub Releases

Preview **1–5** artifacts were built without in-archive license files. **Do not
modify those uploads** unless you publish a new build. Minimum measures are
documented under **“Existing downloadable preview releases”** in
[`THIRD_PARTY_NOTICES.md`](../THIRD_PARTY_NOTICES.md) (release description links,
public source on GitHub, embed notices in the **next** installer).

## References

- Riverbank [PyQt commercial / GPL FAQ](https://www.riverbankcomputing.com/commercial/license-faq)
- [GPL-3.0](https://www.gnu.org/licenses/gpl-3.0.html)