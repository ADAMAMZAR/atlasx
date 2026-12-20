# Security

## What atlasx does in your repository

atlasx reads Markdown files, and runs `git ls-files` and `git check-ignore` in the repository it
checks. It changes no file, runs no code from the repository, and uses no network. The GitHub
Action installs atlasx with pipx, from PyPI or from the action's own code.

## Reporting a vulnerability

Please report security problems privately, through **Report a vulnerability** on this repository's
**Security** tab, not in a public issue. You will get an answer within a week.
