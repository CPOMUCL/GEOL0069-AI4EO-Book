# Editing GEOL0069

This repository contains the teaching source for AI for Earth Observation. Read CONTRIBUTING.md before editing. Keep the scope to the requested lesson or component.

## Find the source

- Match lesson titles to notebook paths in `book/_toc.yml`. The numbered notebooks in `book/weekNN/` supply the lesson text, code, figures and outputs.
- Edit chapter labels and order in `book/_toc.yml`, weekly summaries and Drive links in `book/course.yml`, and references in `book/references.bib`.
- The homepage and reading layout use `book/_templates/`. Styles and interactive controls live under `book/_static/`.
- Keep `book/_build/`, `materials/`, local environments, student submissions and credentials out of commits. Avoid changing the legacy repository or cloud files.

## Make a focused change

- Preserve cell order, IDs, metadata, code and saved output when revising prose. Avoid reformatting the entire notebook. Use British English.
- Do not execute teaching notebooks as part of a documentation edit. Some cells require cloud credentials, download large datasets or write to Drive.
- Keep the weekly downloads workflow. If a new asset is needed, consult the packaging notes in CONTRIBUTING.md.
- For code changes, state whether the saved results need to be refreshed. A successful book build does not validate the science.

## Check and hand back

Use the isolated environment in README.md. From the repository root, run the following commands.

```sh
python scripts/build.py
python scripts/check_links.py
```

For a local preview, serve `book/_build/html` on loopback as described in README.md. A source-only checkout has Drive links without weekly ZIP buttons. The full build requires the local data manifest and files or an external archive host.

Review the changed files, report any new errors and provide the local lesson URL. If working from an extracted ZIP, compare the edited files against the original archive. Leave publication and external sharing to the maintainers unless explicitly requested.
