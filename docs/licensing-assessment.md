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
| PyQt6-sip | `>=13.8,<14` with PyQt6 6.11.0 (e.g. 13.11.0) | BSD-2-Clause (PyPI / `pip show`) |
| PyQt6-Qt6 / Qt | (transitive with PyQt6 pin) | LGPL-3.0 |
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

Six preview releases (`v0.1.0-preview.1`, `v0.2.0-preview.1`–`.5`) shipped without
in-archive license files or published corresponding-source artifacts. **Do not
replace those binaries** unless you publish a new build.

For downloads offered online, **GPLv3 §6(d)** requires **equivalent access** to
**complete corresponding source** alongside (or with clear directions from) the
binary—not merely a public Git URL or `git archive` if that omit build-time steps,
vendored fetches, or reproducibility notes. See **Existing downloadable preview
releases** in [`THIRD_PARTY_NOTICES.md`](../THIRD_PARTY_NOTICES.md).

## References

- Riverbank [PyQt commercial / GPL FAQ](https://www.riverbankcomputing.com/commercial/license-faq)
- [GPL-3.0](https://www.gnu.org/licenses/gpl-3.0.html)