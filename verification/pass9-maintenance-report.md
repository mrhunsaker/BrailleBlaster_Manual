# Pass 9: maintenance and quality gates

## What was built

| Piece | Where | What it does |
| --- | --- | --- |
| Canonical shortcut list | `data/shortcuts.json` | 100 shortcuts, each with a source: guide 69, maintainer-confirmed 11, other programs 19, removed claim 1. The checker fails on any shortcut not listed. |
| Canonical menu-path list | `data/menus.json` | 91 paths: guide 69, guide with different wording 20, Training only 1, removed claim 1. The checker fails on any path not listed. |
| Page status | `data/status.json`, shown in `verification.md` | For each of 17 pages: what it was checked against, live-test status, and what is unconfirmed (20 items on 13 pages). The checker fails if a page carries a "Training only" caveat but lists nothing unconfirmed. |
| Release audit | `scripts/release_audit.py`, `verification/release-audit.md`, `data/guide-headings.json` | One command compares a new guide with the last audit (180 headings), checks paths, shortcuts and margins, runs every gate, and prints next steps. |
| Usability protocol | `verification/usability-test-protocol.md`, `usability-results-template.csv` | Five transcribers, five jobs, what to record, targets, and how to feed results back. |
| Task template | `verification/task-template.md` | A copyable task skeleton with the after-adding checklist. |
| Feedback route | `scripts/add_feedback_links.py`, `scripts/feedback.py` | A "Report a problem with this page" link at the end of every page, opening a GitHub issue prefilled with the page. |
| Policy | `CONTRIBUTING.md` | Maintenance rules, version bump rules (patch, minor, major) and the changelog rules. |

## The gates and how each was proven

The checker (`scripts/check_companion_manual.py`) runs all of these, and both CI workflows already run the checker, using only the standard library. Each rule below was tested by planting a defect and confirming it fails, then removing it and confirming it passes.

| Gate | Planted defect that it caught |
| --- | --- |
| Task format (steps, Check, Watch out, verb-first, examples) | A removed Check; a removed example |
| Task index current | A new heading that was not in the index |
| Doubled bold markers | `****` in a line |
| Table cells, link text, bare URLs | A 130-character table cell; links named "here" and "2"; a bare URL |
| Plain-text edition clean | An unclosed bold marker |
| Braille Formats citations | A section number that was not read |
| Shortcuts and menu paths | An invented key, `F9` and a made-up menu item |
| Caveats listed as unconfirmed | A "Training only" sentence on a page with no entry |
| Feedback line | A removed line; a page with a changed title |
| Email addresses | An address in the text |
| Cards current | A changed card entry |

## A gate that did not work, and the fix

My first version of the shortcut gate used the checker's helper that removes inline code. Shortcuts are written in inline code, so the gate saw none, and passed everything. It showed up only because my planted test contained both a shortcut and a menu path and only the menu path was reported. It now looks inside inline code, and I fixed the table and link-text gate for the same reason. Without that planted test, the gate would have passed forever without checking anything.

## What this pass did not do

- **No accessible-PDF or tagged-PDF check was added.** The PDF workflow checks text and integrity only.
- **The page status "live test" fields are all empty.** Nobody has run anything in BrailleBlaster with NVDA. The gates keep the manual consistent with its sources. They cannot show that it matches the program.
- **The usability protocol has not been run.** Its targets are suggestions.
- **The feedback links need Issues turned on.** The Issues page responds, but GitHub would not report the repository's settings to me.
- **`version.json` was not changed.** Under the new policy this restructure would be a major version. That is your decision.
- **The unreviewed-source category is empty.** A new shortcut or path must be added by hand with a source, so a person decides each one.
