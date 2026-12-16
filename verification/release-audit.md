# Release audit

Run this when a new version of BrailleBlaster, or of its User Guide, is released.

## One command

```bash
python3 scripts/release_audit.py /path/to/brailleblaster-docs/source
```

The folder is the `source` folder of APH's documentation repository (`aphtech/brailleblaster-docs`). The command changes no files. It:

1. Compares the guide's headings with `data/guide-headings.json` and lists every new, removed or renamed section.
2. Checks every menu path and shortcut in the manual against the guide, every Appendix B shortcut against the manual, and the margin formula against Appendix A.
3. Runs every quality gate: structure and rules, task format, the task index, the quick-reference cards, the page status, and the feedback lines.
4. Prints the next steps.

It exits with a non-zero code if a gate fails.

## One prompt

For the content work that a script cannot do, use `manual_improvement_prompt.json` in the repository root. Run its passes one at a time with the new guide as the source. After a release, these usually matter most:

- `verify_against_application`, to turn the changed claims into tests.
- `coverage_gaps`, for new sections the audit lists.
- `accuracy_and_rules`, to recheck numbers and citations.

## After the run

1. Update each task that the audit flagged.
2. Run `python3 verification/refresh_canonical.py <guide source>` and review the diff of `data/shortcuts.json` and `data/menus.json`.
3. Refresh `data/guide-headings.json`, and update `data/status.json` (the `checked_on` date, `live_test` and `unverified` fields).
4. Run the tests in `verification/test-plan.md` on the new version with NVDA, and record the results.
5. Add a CHANGELOG entry, and bump `version.json` as CONTRIBUTING.md describes.
6. If the guide changed what a Braille Formats rule means, read the section in BANA's web edition before you change a `§` citation, and update `verification/verified-citations.json`.
