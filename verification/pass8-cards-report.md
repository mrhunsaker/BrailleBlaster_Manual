# Pass 8: quick-reference cards

## What was built

| Card | Entries | Contents |
| --- | --- | --- |
| First ten minutes | 10 | Version, page and code settings, open, check, preview, save, export, read the BRF, test emboss |
| Top shortcuts | 14 keys, the 11 menu keys, and the loadout keys | Chosen by how many tasks use them, plus the keys every job needs |
| Start and finish a job | 7 and 8 | Checklists from the job-management and output tasks |
| What went wrong | 10 | Only problems that the 3.3 guide documents, each with the first thing to check and a link |

Each card is on one page in the manual, as a print file, and as a braille-ready text file. All are built from `data/cards.json`.

## Layouts and how they are built

- **Page in the manual.** `my-book/src/quick-cards.md`, with each entry linked to its task.
- **Print.** `my-book/src/cards/<id>.html`. Letter paper, 13-point sans-serif text, 0.75-inch margins, one list per group.
- **Braille-ready.** `my-book/src/cards/<id>.txt`. One entry per line and no blank lines, because BrailleBlaster ignores blank lines in plain text. Open it with `Ctrl+O` and save a BRF.
- **Build.** `python3 scripts/build_cards.py`. The checker runs it with `--check`, and mdBook publishes the files with the site.

## Results of the fit checks

Run with `python3 verification/check_card_fit.py`.

| Card | Printed | Braille (UEB grade 2, LibLouis 3.40) |
| --- | --- | --- |
| First ten minutes | 1 page | widest line 29 cells, 11 lines |
| Top shortcuts | 1 page | widest line 35 cells, 22 lines (at the limit) |
| Start and finish a job | 1 page | widest line 29 cells, 18 lines |
| What went wrong | 1 page | longest entries wrap to two lines, 20 lines |

Measuring the real translation caught things that character counts missed. "File > Export > Save BRF/PEF" is 38 cells, because each `>` takes two cells and each capital adds an indicator, so it became "Export the BRF or PEF". "Ctrl+Down, Ctrl+Up: next, previous" was also 38 cells and became "Ctrl+Down/Up: next, previous".

## What this pass did not do

- **The limits are assumptions.** The 3.3 guide gives no default cells per line or lines per page. The cards assume 36 cells and 22 lines, which is conservative for the usual 40 by 25 page, and should be confirmed in the Braille Preview.
- **Braille measured outside BrailleBlaster.** The widths come from LibLouis with the standard UEB tables, not from BrailleBlaster's own formatting of a Body Text paragraph.
- **Print fit measured in WeasyPrint,** not in every browser. The cards use about half a page, so there is room.
- **The card contents are not user-tested.** The shortcuts were chosen by use in this manual, not by measuring what transcribers press. I wrote the "What went wrong" problems from the guide and did not rank them by how often they happen.
- **No tagged-PDF edition.** The cards are HTML, which prints from a browser.
- **The shortcuts card has 14 keys, not 25,** because the card has to fit one embossed page and the menu letters take four lines.
