# Contributing

Thank you for helping. Bug reports, fixes and new kinds of reference to check are all welcome.

- **Reporting a bug:** open an issue with the Markdown line, the command you ran, and what it
  printed. atlasx should never report a file that exists, so a wrong report is the most useful bug
  to send.
- **Changing the code:** the [development guide](docs/12_guidelines/01_development.md) covers
  setting up, the checks to run, and the rules the code follows.
- **Finding something to work on:** the issues labelled
  [good first issue](https://github.com/Marshal-GG/atlasx/labels/good%20first%20issue) say what to
  change and where. Say on the issue that you are taking it, so that nobody else starts the same
  work.

Every guard in atlasx has a test, and a mutation in `seeitfail/checks.txt` that proves the test
catches it. A pull request that adds a guard adds both.

What you contribute is published under the project's licence, [Apache-2.0](LICENSE), as its
section 5 describes.
