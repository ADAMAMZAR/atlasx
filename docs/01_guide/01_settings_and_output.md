# Settings and output

## Options

| Option | What it does |
|---|---|
| `--root PATH` | The repository to check. Default: the current folder. |
| `--exclude GLOB` | Skip the Markdown files that match, at the top of the repository or in any folder. Give it more than once for more. |
| `--links-only` | Check links only, not paths written as code. |
| `--json` | Print the findings as JSON. |
| `--format FORMAT` | `text`, the default, or `github`: see [the formats](#the-formats). Not with `--json`. |

`atlasx --version` prints the version, and `atlasx check --help` the options.

## Settings in pyproject.toml

To use the same settings in local runs and in CI, add a `[tool.atlasx]` table to the
`pyproject.toml` at the top of the repository being checked:

```toml
[tool.atlasx]
exclude = ["drafts/*", "notes/*"]
links-only = true
```

Both are optional. Each `--exclude` adds a glob to these and to the built-in ones, and either
`--links-only` or `links-only = true` checks links only. A repository with no `pyproject.toml`, or
no `[tool.atlasx]` table in it, uses the built-in settings alone.

A glob matches from the top of the repository, and also from any folder: `drafts/*` skips the files
in a `drafts` folder wherever it is. Letter case counts.

## The formats

**Text**, the default: one line for each reference to a missing file, then a line that counts them.

```text
README.md:5: src/refunds.py does not exist
1 reference to a missing file in 1 of 3 Markdown files
```

In a terminal, the missing paths are drawn in colour; anywhere else the output is plain. Set
`NO_COLOR` or `FORCE_COLOR=0` to keep it plain, or `FORCE_COLOR` to ask for colour anywhere.
`TERM=dumb` keeps it plain too, unless `FORCE_COLOR` is set.

**JSON**, with `--json`: a list with one object for each finding, and nothing else.

```json
[
  {"doc": "README.md", "line": 5, "target": "src/refunds.py", "kind": "code"}
]
```

`kind` is `link` for a Markdown link, and `code` for a path written as code.

**GitHub**, with `--format github`: one `::error` line for each finding, which GitHub Actions shows
on the pull request's line, then the line that counts them.

```text
::error file=README.md,line=5::src/refunds.py does not exist
1 reference to a missing file in 1 of 3 Markdown files
```

## The exit status

| Status | When |
|---|---|
| 0 | No reference to a missing file |
| 1 | At least one |
| 2 | Nothing was checked: an option is wrong, or `--json` was given with `--format github`; `--root` is not a folder; or the settings in `pyproject.toml` are not valid, because it is not TOML, `[tool.atlasx]` holds an unknown setting, or a value is of the wrong type |
