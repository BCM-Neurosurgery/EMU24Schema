# Changelog

All notable changes to EMU24Schema are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses
[Semantic Versioning](https://semver.org/).

Starting with 2.1.1, every push to `main` is a tagged release. Earlier versions were tagged
after the fact on the commits that marked each milestone. The package metadata in those older
commits may report a different version; the git tag is authoritative.

## [2.1.1] - Unreleased

### Added
- Project documentation: expanded README, this changelog, and `CITATION.cff`.
- Package metadata: repository URL, Python requirement, dependencies, and `emu24.__version__`.
- Release workflow (`.github/workflows/release.yml`): every push to `main` is tagged and published
  as a GitHub Release, and pull requests are checked for a version bump.

### Changed
- `pandas` is now a declared dependency (it was already required by
  `add_patient_brainregions.py`).
- `setup.py` reads its version from `emu24/__init__.py`.

### Fixed
- `.gitignore` no longer hides `CHANGELOG.md`, and now ignores `build/` and `dist/`.

## [2.1.0] - 2026-10-26

### Added
- `populate.py --patients-file` runs the populate for each active patient listed in a TOML file.
  Without it, all patients are populated (#17).

### Changed
- Updated the default production data-lake path.

## [2.0.3] - 2026-06-04

### Added
- Noncommercial research license (`LICENSE.md`).

## [2.0.2] - 2026-04-28

### Fixed
- Errors during stitching are suppressed and logged, so one bad task no longer halts a populate run
  (#16).

## [2.0.1] - 2025-12-17

### Fixed
- `NSPChunks` catches a broader range of exceptions, so one bad chunk no longer halts a populate
  run (#15).

### Removed
- Accidentally committed `build/` directory.

## [2.0.0] - 2025-10-10

Major release that adds electrode and brain-region tables (#14). Note that the package metadata at
this commit still reports version 1.2.0; the `v2.0.0` tag is authoritative.

### Added
- Electrode tables: `ProbeConfig`, `Probes` (with direction unit vectors), `MacroContacts` and
  `MicroContacts`. Micro contacts are identified from montage labels.
- `TargetRegions` lookup table of regex rules that parse probe labels into target regions.
- Atlas tables for macro contacts: `RoiD2009`, `RoiDk2005`, `RoiXtract`, `Matter`, `AreaFsVox` and
  `MatterFsVox`.
- `add_patient_brainregions.py` imports probes, contacts and atlas labels from electrode
  reconstructions.
- `deduplicate_task_comments.py` removes duplicate Start/Stop comments. It only prints by default,
  with `--commit` and `--noconfirm` options (#11).
- `purge.py` deletes a patient from all tables (#8).
- `populate.py --patient` limits a run to one patient.
- `connect()` accepts a username and password directly or reads them from `DJ_USER`/`DJ_PASSWORD`.
- Basic README with setup instructions.

### Fixed
- Comment IDs use the maximum existing ID instead of the row count, which prevents duplicate IDs
  (#12).
- Tolerate both `$TASKERR` and `$TASKERROR` task-end markers, and fix how stitching handles
  errored task ends.
- Better start-comment detection (#7); TaskID comments and files without `$` comments are now
  inserted correctly.
- Stitching errors are logged with the failing key instead of crashing the run.
- Hardcoded file paths in the deploy settings.
- Stitched entries are replaced, not duplicated, when an output file is overwritten (#9).

## [1.2.0] - 2024-06-06

### Added
- `TaskIDComments` table; stitched file names are generated from the task ID.
- A `NOCOMMENT` marker is stored for empty chunks so they are not recomputed.

### Changed
- Renamed `task_id` to `comment_id`, and simplified TaskComment fields (the payload is stored
  under `comment`).
- Start/stop chunk added to the `StitchedChunks` primary key; only file names are stored for
  start/stop files.
- Timestamps are stored as `bigint`.
- Stitching is aggressive by default; NSP IDs are removed from output folder names.

### Fixed
- Duplicate detection and projection issues in `StitchedChunks`.
- Stitched output folder for the production deployment.

## [1.1.0] - 2024-05-08

First production deployment.

### Added
- `populate.py` script to populate all computed tables.
- End-to-end stitching of TOC-mode chunks into task-mode NEV/NSx files.
- `NSPChunks` handles missing NS3 or NS5 files.
- Patient/admission creation script and an importable connection helper (`emu24.helper`).

### Changed
- Package reorganized to be installable with pip; connection and store settings moved out of the
  schema into `emu24/settings.py`.

## [1.0.0] - 2024-04-22

Initial schema.

[2.1.1]: https://github.com/BCM-Neurosurgery/EMU24Schema/compare/v2.1.0...v2.1.1
[2.1.0]: https://github.com/BCM-Neurosurgery/EMU24Schema/compare/v2.0.3...v2.1.0
[2.0.3]: https://github.com/BCM-Neurosurgery/EMU24Schema/compare/v2.0.2...v2.0.3
[2.0.2]: https://github.com/BCM-Neurosurgery/EMU24Schema/compare/v2.0.1...v2.0.2
[2.0.1]: https://github.com/BCM-Neurosurgery/EMU24Schema/compare/v2.0.0...v2.0.1
[2.0.0]: https://github.com/BCM-Neurosurgery/EMU24Schema/compare/v1.2.0...v2.0.0
[1.2.0]: https://github.com/BCM-Neurosurgery/EMU24Schema/compare/v1.1.0...v1.2.0
[1.1.0]: https://github.com/BCM-Neurosurgery/EMU24Schema/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/BCM-Neurosurgery/EMU24Schema/releases/tag/v1.0.0
