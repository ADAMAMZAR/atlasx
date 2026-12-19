# Changelog

Versions are YEAR.MONTH.PATCH, worked out from the `VERSION` file and the release tags.

## Unreleased

## 2026.12.2 (2026-12-19)

- The action is named `atlasx check`: the GitHub Marketplace needs a name no GitHub account
  already has.

## 2026.12.1 (2026-12-19)

- A GitHub Action, `uses: Marshal-GG/atlasx@<version>`, runs `atlasx check`, with
  `root`, `exclude` and `links-only` as inputs.

## 2026.12.0 (2026-12-19)

- First release. `atlasx check` lists the links and file paths in Markdown files that point at
  files which no longer exist, and exits with 1 when it finds one.
