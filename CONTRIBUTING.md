# Maintaining the course

## First edit

**With GitHub** — open a clone of [the course repository](https://github.com/CPOMUCL/GEOL0069-AI4EO-Book) in your editor. Start a new branch from the latest `main`, for example `week02-introduction`. After reviewing your edits, push that branch and open a pull request. The **Course book** workflow checks the book and attaches a downloadable **GEOL0069-preview**. Open the run from the [Actions tab](https://github.com/CPOMUCL/GEOL0069-AI4EO-Book/actions/workflows/book.yml), download the artifact and extract it. Open `intro.html` to review the proposed lesson. This works without a local Python installation.

Open the folder that contains `AGENTS.md`, `book/` and `scripts/`. For example, to revise the explanation of sea ice classification, open [the second Week 2 notebook](book/week02/02-sea-ice.ipynb) in Jupyter or VS Code. Edit the Markdown cell, save the file and preview the result. The notebooks in the shared Drive folders can be older copies.

**Using a coding agent** — open the same folder and paste this prompt. Replace the example request with the change you want.

> Read AGENTS.md and CONTRIBUTING.md. In Week 2, clarify the introduction to sea ice and lead classification for a student new to remote sensing. Edit only the relevant Markdown cells. Preserve code and saved outputs. Build the book, run the link checks and show me the diff and local preview. Leave the changes local for review.

**Preview** — follow the [setup commands](README.md#build-and-preview-locally) once. With the environment active, run `python scripts/build.py` and `python scripts/check_links.py` after each change. Refresh the [example lesson](http://127.0.0.1:8769/week02/02-sea-ice.html) while the local server is running. The build reads saved outputs without running the experiments.

**Return the edit** — for a ZIP review, send the changed source files to Weibin with their paths. For a GitHub checkout, make the edit on a short branch, review the diff and open a pull request against `main`. Mention any new data requirements and which checks you ran. Weibin can review the changes and refresh the weekly student download.

## Where to edit

| To change | Edit |
| --- | --- |
| Lesson text, code or saved figures | The notebook under `book/weekNN/` |
| Chapter labels and sequence | `book/_toc.yml` |
| Weekly summaries, material folders, ZIP hosting | `book/course.yml` |
| Citations | `book/references.bib` |
| Homepage and reader | `book/_templates/home.html` and `layout.html` |
| Styling, interactions and photos | `book/_static/` and [image credits](CREDITS.md) |

## Update a lesson

1. Work on a branch. Edit a notebook in Jupyter, VS Code or Colab. For Colab, save the edited notebook back to the same relative path on your branch.
2. Preserve useful plots and examples. Review saved output and metadata for personal information, credentials and errors. Avoid unrelated output changes.
3. Run the build and link check from the [README](README.md). Review the affected page and its download. Submit changes with a brief explanation of the learning outcome.

## Add a lesson

Use a stable filename such as `book/week04/03-waveforms.ipynb`. Add its extensionless path and a short title under the corresponding week in `book/_toc.yml`. The home grid, reading navigation and search list use these entries. Keep the project week last and the preparation notebook first.

For new weeks, add a matching key to `book/course.yml` and a credited image under `book/_static/scenes/weekNN.jpg`. Use paths such as `../_static/images/example.png` from notebooks. The web build resolves these paths. Colab does not automatically copy sibling files to its runtime.

## Weekly downloads

Each week has one archive named `GEOL0069-Week-NN.zip`. Its notebooks come from the table of contents. Its notes and Drive link come from `book/course.yml`. Add new local illustrations to `ASSETS` in `scripts/weekly.py`.

* To build the ZIPs locally, place approved course files under `materials/weekNN/` as listed in `scripts/materials.yml`. Paths and exact file sizes in bytes are checked before packaging. Add entries deliberately and keep submissions, personal files and credentials out. The builder reuses unchanged ZIPs under `book/_build/html/downloads/`.
* If you change a file’s contents while preserving the same size and timestamp, rebuild that archive from scratch. Test the archive and check its instructions after each update.
* To serve prebuilt ZIPs externally, put their shared HTTPS base URL in `archive_base_url` in `book/course.yml`. Verify student access separately. Use a clean build directory when switching to remote hosting so old bundles are not uploaded.
* A source-only checkout with neither local data nor a remote archive URL keeps the shared folder links. It omits the ZIP buttons. The public site currently uses these Drive links. Keep the weekly archives local until a separate release is approved.

The data manifest covers the public weekly examples, including IRIS toy data for Week 1, two Week 2 CNN models reused in Week 3, the RGB bands used in Week 4 and selected GPOD and SRAL tracks. Week 8 includes a prepared GPOD table. Retain the missing-file notice until the separate sea level CSV is available and verified.

## Publication

Changes to `main` go live at [the course website](https://cpomucl.github.io/GEOL0069-AI4EO-Book/) after the automated checks pass. Pull requests generate downloadable previews only. Review notebook outputs, sharing links and privacy before pushing any public branch.

## Build behaviour

Run `python scripts/build.py` from the project root. This reads the site settings and prepares the template context for Jupyter Book. Only tracked source files are needed for the reading pages. Do not commit `_build`.

The initial build reports unsupported Colab display metadata and syntax highlighting warnings. Check new warnings, especially missing images and citations. The local checker verifies files, section targets and ZIP integrity and notebook contents. External Drive permissions, accounts, compute requirements and numerical results need separate testing.
