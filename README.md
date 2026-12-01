# EMU24Schema: EMU 24/7 Stitching Schema

[![Latest release](https://img.shields.io/github/v/release/BCM-Neurosurgery/EMU24Schema?sort=semver)](https://github.com/BCM-Neurosurgery/EMU24Schema/releases)
[![License: BCM non-commercial](https://img.shields.io/badge/license-BCM%20non--commercial-blue)](LICENSE.md)
<!-- TODO: add the Zenodo DOI badge once the repository is archived, e.g.
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.XXXXXXX.svg)](https://doi.org/10.5281/zenodo.XXXXXXX) -->

EMU24Schema is a [DataJoint](https://www.datajoint.com/) schema and processing pipeline for
continuous (24/7) recordings in the Epilepsy Monitoring Unit (EMU). It catalogs every Blackrock
Neural Signal Processor (NSP) recording made during a patient's admission. It also stitches the
continuously acquired TOC-mode NEV/NS3/NS5 file chunks into task-mode files, one per experimental
task. Recordings are linked to patients, admissions, implanted electrodes and their anatomical
brain regions.

EMU24Schema is part of the Baylor College of Medicine (BCM) Department of Neurosurgery software
platform for continuous multimodal recordings in the EMU.

## Overview

The pipeline is organized as a DataJoint table hierarchy, defined in
[`emu24/schema.py`](emu24/schema.py).

**Patients and electrodes**

```
Patient
└── Admission
    ├── ProbeConfig                  imaging files and time range for an electrode configuration
    │   └── Probes                   implanted probes: target region, hemisphere, direction vector
    │       ├── MacroContacts        macro contacts with native coordinates
    │       │   └── RoiD2009, RoiDk2005, RoiXtract, AreaFsVox, Matter, MatterFsVox   atlas labels
    │       └── MicroContacts        microwire contacts
    └── TOCInstance                  one continuous (TOC-mode) recording session
        ...
TargetRegions (lookup)               regex rules that map probe labels to target regions
```

**Recordings and stitching**

```
TOCInstance
├── NEVChunks, NS3Chunks, NS5Chunks  raw file chunks per NSP, stored in the data lake
└── NSPChunks                        (computed) matched NEV + NS3 + NS5 chunk sets
    └── TaskComments                 (computed) task annotations parsed from NEV comments
        ├── StartComments            (computed) task start markers
        ├── TaskIDComments           (computed) task identifiers (EMU-####)
        └── StopComments             (computed) task stop markers
            └── StitchedChunks       (computed) task-mode NEV/NS3/NS5 files, written to the stitched store
```

Raw chunk tables are registered by upstream data ingestion. Computed tables are filled by
`scripts/populate.py`, which calls DataJoint's `populate()`.

## Requirements

- Python ≥ 3.9
- A DataJoint-compatible MySQL server (local development expects `localhost:3306`)
- Read access to the BCM-Neurosurgery repositories
  [`Blackrock-Python-Utilities`](https://github.com/BCM-Neurosurgery/Blackrock-Python-Utilities) (`brpylib`) and
  [`pyNsXStitch`](https://github.com/BCM-Neurosurgery/pyNsXStitch), which are installed over SSH
- Python packages listed in [`requirements.txt`](requirements.txt)

## Installation

```bash
git clone git@github.com:BCM-Neurosurgery/EMU24Schema.git
cd EMU24Schema
python -m venv .venv && source .venv/bin/activate
pip install .            # or: pip install -r requirements.txt
```

To install a specific release, check out its tag first (for example, `git checkout v2.1.1`).

## Configuration

Settings are read from environment variables in [`emu24/settings.py`](emu24/settings.py).

| Variable | Purpose | Default |
|---|---|---|
| `ENVIRONMENT` | `development` (or `dev`), `deploy`, or `production` (or `prod`). Selects the database name and storage paths. | `development` |
| `DJ_DATABASE_HOST` / `DJ_DATABASE_PORT` | MySQL host and port | `localhost` / `3306` |
| `DJ_USER` / `DJ_PASSWORD` | Database credentials used by the scripts | none |
| `DATALAKE_PATH` | Base path of the raw data lake (`Ext_Chunk` store) | required in development |
| `STITCHED_PATH` | Output directory for stitched files (`Ext_Stitch` store) | required in development |
| `PROJECTWORLDS_PATH` | Root of the patient imaging/electrode-reconstruction data | required for brain-region import |
| `LOGGING_PATH` | Log file for computed-table errors | `./log.txt` in development |

Development mode uses the `emu24_stitch_dev` database with DataJoint safe mode off. It is the
recommended mode for development. Production uses `emu24_stitch` with safe mode on.

## Usage

### Interactive

```python
from emu24.helper import *
connect()                  # uses DJ_USER / DJ_PASSWORD, or connect(username=..., password=...)
from emu24.schema import *

Patient()                  # browse tables
StitchedChunks() & "emu_id=62"
```

### Scripts

All scripts in [`scripts/`](scripts/) connect to the database configured for the current
`ENVIRONMENT`. Run them from the repository root, for example `python -m scripts.populate --help`.

| Script | What it does |
|---|---|
| `populate.py` | Runs all computed tables (NSPChunks → comments → StitchedChunks). `--patient <EMU id>` limits the run to one patient. `--patients-file active.toml` runs every patient listed as a top-level key in the TOML file. `--list-patients` and `--list-nsps` list what is available. |
| `add_patient_admission.py` | Interactively registers a new patient and/or admission. |
| `add_patient_brainregions.py` | Imports probes, contacts and atlas labels from each patient's electrode reconstruction under `PROJECTWORLDS_PATH`. |
| `deduplicate_task_comments.py` | Finds duplicate Start/Stop comments per patient, task and NSP. It only prints by default; pass `--commit` to delete and `--noconfirm` to skip the prompt for each deletion. |
| `purge.py` | Deletes a patient (`--patient <EMU id>`) and all of their dependent rows. |
| `drop_schema.py` | Drops the whole schema. Refuses to run when `ENVIRONMENT=prod`. |
| `add_test_data.py` | Inserts a sample patient and admission for local testing. |

Login options for the scripts: `-u/--username` and `-p/--password`. Using the `DJ_USER` and
`DJ_PASSWORD` environment variables is preferred.

## Releases and versioning

Releases are listed on the [GitHub Releases page](https://github.com/BCM-Neurosurgery/EMU24Schema/releases),
and changes are documented in [`CHANGELOG.md`](CHANGELOG.md). The project follows
[Semantic Versioning](https://semver.org/):

- **Major:** breaking schema changes, meaning tables or keys that existing deployments must migrate
- **Minor:** new tables, scripts or features
- **Patch:** bug fixes

**Every push to `main` is a tagged release.** When a pull request merges, the
[Release workflow](.github/workflows/release.yml) creates the tag `v<version>` and a GitHub
Release, using that version's `CHANGELOG.md` section as the release notes. The installed version
is available as `emu24.__version__`.

## Contributing

Clone the repository, commit your changes on a dedicated branch, and open a pull request to
`main`. Because every merge to `main` becomes a release, each pull request must:

1. Bump `__version__` in [`emu24/__init__.py`](emu24/__init__.py). `setup.py` reads it from there.
2. Add a `## [x.y.z] - YYYY-MM-DD` section to [`CHANGELOG.md`](CHANGELOG.md).
3. Update `version` and `date-released` in [`CITATION.cff`](CITATION.cff).

The Release workflow checks these on every pull request and fails if the version was already
released. For local development, set up a DataJoint-compatible MySQL database on
`localhost:3306`, keep `ENVIRONMENT` unset (development mode), and set `DATALAKE_PATH` and
`STITCHED_PATH` (see [Configuration](#configuration)).

## How to cite

If you use this software, please cite:

> T. Fraczek et al., "Software platform for continuous multimodal recordings in the Epilepsy
> monitoring unit," in preparation, 2026.

Contact Tomasz Fraczek (tomek.fraczek@bcm.edu) for the latest publication to cite. Citation
metadata for the software itself is in [`CITATION.cff`](CITATION.cff); GitHub's
"Cite this repository" button uses it.

## License

Copyright © 2026 Baylor College of Medicine. The software is licensed for noncommercial research
use; see [`LICENSE.md`](LICENSE.md). For commercial use, contact the BCM Innovation Institute at
innovationinstitute@bcm.edu.

## Authors

Tomek Fraczek, Paul J Steffan, Taha Ismail and Yewen Zhou, Department of Neurosurgery,
Baylor College of Medicine.
