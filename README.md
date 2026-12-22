# GEOL0069 · AI for Earth Observation

University College London · Michel Tsamados and Weibin Chen

A ten-week Jupyter Book course on satellite imagery, sea ice, ocean altimetry and machine learning. Start with [Colab setup](book/week01/01-preparation.ipynb), browse the [curriculum](book/_toc.yml) or read the [project ideas](book/week10/01-projects.ipynb).

**[Read the course online](https://cpomucl.github.io/GEOL0069-AI4EO-Book/)** · [Weekly materials](https://cpomucl.github.io/GEOL0069-AI4EO-Book/intro.html#resources)

## Review the current book

Open [Course book builds](https://github.com/CPOMUCL/GEOL0069-AI4EO-Book/actions/workflows/book.yml), select the latest successful run on `main` and download **GEOL0069-preview** under **Artifacts**. Extract the ZIP and open `intro.html`. You can read the lessons without installing Python. The preview stays available for 14 days. A new build creates a fresh preview.

## For teaching staff

Start with the [editing guide](CONTRIBUTING.md#first-edit). It includes a prompt you can paste into a coding agent. A fresh checkout can preview all 29 lessons without downloading the teaching datasets. In this mode the materials buttons open the shared Drive folders. Weekly ZIP buttons appear when an archive source is available.

## Use the book

Select **Week materials** on a lesson page to open that week’s Google Drive folder. Save copies of the notebook and required data in your own Drive before starting a practical. Adjust example paths before running cells and keep your results in Drive.

Some exercises depend on previous work, live services or further data. The Week 8 sea level lesson requires `all_data_20.csv`, which was unavailable in the shared folder.

## Build and preview locally

The preview was tested with Python 3.10 and Jupyter Book 0.15.1. Run these commands from the project root in an isolated environment. The requirements cover the book builder only. The build reads saved outputs and never trains models or executes notebook cells.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/build.py
python scripts/check_links.py
python -m http.server 8769 --bind 127.0.0.1 --directory book/_build/html
```

Open [the local preview](http://127.0.0.1:8769/intro.html). Stop the server with Ctrl+C. The generated site and large course files are ignored by Git. See [weekly downloads](CONTRIBUTING.md#weekly-downloads) for the packaging and hosting options.

## Provenance

This independent local edition was prepared from [CPOMUCL/GEOL0069-AI4EO at c02fbc8](https://github.com/CPOMUCL/GEOL0069-AI4EO/tree/c02fbc80c66537426add43ae52a507c2a13aefa4). See [original filenames](scripts/originals.yml), [image credits](CREDITS.md) and the [DM Sans licence](book/_static/fonts/OFL.txt).

The migration retains the 29 lessons listed in the original contents, their code and linked teaching assets. It reorganises filenames, adjusts local references and headings, updates setup guidance, adds a missing bibliography entry and clears one obsolete import error in Week 6. There are no changes to model training or predictions. The previous repository retains other notebooks and the full history.
