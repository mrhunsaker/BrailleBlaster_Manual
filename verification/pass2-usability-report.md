# Pass 2: lookup usability

Measured with `scripts/lint_tasks.py` across the 12 task chapters.

| Measure | Before | After |
| --- | --- | --- |
| Tasks | 122 | 126 |
| Tasks with issues | 96 | 0 |
| Tasks with no Check or Done when | 87 | 0 |
| Procedures over nine steps | 3 | 0 |
| Job recipes with a Done when | 0 of 10 | 10 of 10 |

## What changed

- Added a Check or Done when to every task. Each states a result you can see in the Print View, Braille View, Braille Preview or Style View, or a decision you can record.
- Added Watch out notes where the sources describe a real failure mode (for example "the page break needs text after the cursor", "a lone picture is dropped on import", "Save Translation Globally sends the correction to APH").
- Split tasks that held two procedures. The old anchors `#add-line-numbers` and `#find-and-replace-by-formatting` still exist.
- Added the task linter to the structural checker, so these rules hold from now on.

## What this pass did not do

- **No usability test with real users.** The measures are structural. They show that every task has steps and a result. They do not show that a transcriber can find the task, or that the Check wording is clear. The recommended test is five transcribers doing five jobs with only the Manual, recording time to find the task and any stalls.
- **Check lines are written from documented behaviour.** They tell you where to look. They have not been confirmed in a live copy of BrailleBlaster, and none states an NVDA announcement.
- **Titles were not rewritten for plain-language search.** That belongs to pass 4 (findability).
- **Prerequisites** are stated inside the steps where the sources give them. No separate "Needs" line was added.

## Next

Pass 3 (coverage gaps) and pass 4 (findability) are the best next steps. The unverified items in `verification.md` still need live tests.
