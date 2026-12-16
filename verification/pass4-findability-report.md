# Pass 4: findability

## Result

Twelve queries written in a transcriber's plain words, run through `scripts/search_probe.py` (an approximation of the book's search: every word must match, title counts double, crude stemming).

| | Before | After |
| --- | --- | --- |
| Queries that reach the right task in the top 3 results | 4 of 12 | 11 of 12 |
| Queries with no results at all | 5 | 0 |

The failing query is "save a braille file". The task (Export a BRF or PEF) is one click from the **Save a BRF or PEF** row in Find a task, which meets the acceptance test of "top three results or one click from the index". Real search ranking may differ from the approximation, so treat the numbers as a before-and-after comparison, not as proof.

## What changed

| Change | Count |
| --- | --- |
| **Also called** lines (plain words, old names, print terms) | 90 tasks |
| **Related** links, both directions | 99 tasks |
| Messages indexed on `messages.md` | 28 (every quoted message in the 3.3 guide and command-line appendix, plus the "New Document." tab label) |
| Glossary entries | 29 to 57, 51 of them linked to a task |
| Tasks reachable from Find a task | all 151 headings, through a generated list |

The generated list is built by `scripts/build_task_index.py`. The checker fails if it is out of date, so a new task cannot be left out.

## What this pass did not do

- **No real user queries.** The twelve queries are mine. The best test is to log what transcribers search for, and to ask five of them to find tasks using only the search box.
- **The synonyms are reasoned, not measured.** They come from the guide's wording and braille practice. Some will never be used, and some missing ones will show up in real use.
- **Task titles were not rewritten.** The anchors are linked from many places, so the plain-word coverage went into body text. If real use shows a title is not the word people use, rename it and update the links.
- **Not tested with the real search.** `mdbook serve` would show the true results.

## Next

Pass 5 (accessibility of the Manual itself) is the natural next step: tables that deliver procedures, link text, and the braille and plain-text editions. The messages list and the "Also called" lines should be reviewed again when the unverified items in `verification.md` are tested.
