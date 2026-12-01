import re
from pathlib import Path

from setuptools import setup, find_packages

here = Path(__file__).parent

# Single source of truth for the version: emu24/__init__.py
version = re.search(
    r'^__version__\s*=\s*["\']([^"\']+)["\']',
    (here / 'emu24' / '__init__.py').read_text(encoding='utf-8'),
    re.M,
).group(1)

setup(
    name='emu24',
    version=version,
    description=(
        'DataJoint schema and pipeline for continuous (24/7) Epilepsy Monitoring Unit recordings: '
        'catalogs Blackrock NSP data and stitches TOC-mode NEV/NSx chunks into task-mode files.'
    ),
    long_description=(here / 'README.md').read_text(encoding='utf-8'),
    long_description_content_type='text/markdown',
    author='Tomek Fraczek',
    author_email='tomek.fraczek@bcm.edu',
    url='https://github.com/BCM-Neurosurgery/EMU24Schema',
    project_urls={
        'Source': 'https://github.com/BCM-Neurosurgery/EMU24Schema',
        'Releases': 'https://github.com/BCM-Neurosurgery/EMU24Schema/releases',
        'Changelog': 'https://github.com/BCM-Neurosurgery/EMU24Schema/blob/main/CHANGELOG.md',
    },
    license='BCM noncommercial research license (see LICENSE.md)',
    packages=find_packages(),
    python_requires='>=3.9',
    install_requires=[
        'datajoint',
        'numpy',
        'scipy',
        'pandas',
        'tomli; python_version < "3.11"',
        'brpylib @ git+ssh://git@github.com/BCM-Neurosurgery/Blackrock-Python-Utilities.git@main',
        'pyNsXStitch @ git+ssh://git@github.com/BCM-Neurosurgery/pyNsXStitch.git@main',
    ],
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: Other/Proprietary License',
        'Intended Audience :: Science/Research',
        'Topic :: Scientific/Engineering :: Medical Science Apps.',
        'Operating System :: OS Independent',
    ],
)
