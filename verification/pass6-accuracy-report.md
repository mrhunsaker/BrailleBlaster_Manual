# Pass 6: accuracy and rules

## What was checked, and how

| Check | Method | Result |
| --- | --- | --- |
| Menu paths | Every **Menu > Item** path in the Manual searched for in the 3.3 guide and command-line appendix | 90 distinct. 69 match exactly. 19 have the item or the last two segments in the guide, because the guide writes dialog fields differently. 2 are not in it (the eBraille export, which is from the Training, and a sentence on the verification page). |
| Shortcuts | Every shortcut in the Manual searched for in the guide | 97 distinct. 19 are not in the guide: 11 menu access keys (confirmed by the maintainer), 5 Word and LibreOffice keys, 2 screen-reader keys, and one mention on the verification page. |
| Completeness | Every Appendix B shortcut searched for in the Manual | 65 rows. The only three not named are typeforms 2 to 4, which the Manual gives as the range `Shift+Alt+1` to `5`. |
| Margins | 25 list, exercise, poetry, glossary and index rows in Appendix A tested against first = 2k − 1, runover = 2n + 1 | 0 differ. Rows for 6 to 8 levels follow the formula and are marked as extrapolated. |
| Numbers | Page defaults, relaxer levels, embosser values, Lines Before and After, Page Side, line-number digits, number-line markers, operands, matrix size, open documents, style levels, the NIMAS 7-5 note | All confirmed in the guide, except the "about 40 cells by 25 lines" claim, which the guide does not make. It was removed. |
| Citations | Braille Formats §4.2.1, §4.2.2, §4.3.7, §4.3.9, §4.5.5, §4.6.6, §4.8, §5.1, §5.3, §5.4 and §5.5 read in BANA's web edition | All cited section numbers exist and say what the Manual says, after the corrections below. |
| Editions | BANA and ICEB pages | BF2016, UEB Rules Third Edition (2024) and GSTG 2022 are the current editions. |

Run `python3 verification/audit_against_guide.py <path to brailleblaster-docs/source>` to repeat the mechanical checks against a new guide.

## Corrections

- **Headings.** The old 5 or 6 level row said the lowest levels become paragraph headings. BF §4.2.1 says Cell 7 is used only for the lowest level and Centered is extended upward. The mapping now follows the rule and stays a style-sheet decision.
- **Emphasis.** The keep-or-ignore list was missing several §5.3 cases and the requirement in §5.3.2 to §5.3.4 to note the change on the Transcriber's Notes page. The decision guide was brought in line.
- **Cells per line.** "About 40 cells by 25 lines" was not in the guide and the arithmetic gives 39. Removed.
- **Music braille.** The Manual claimed a fact about BrailleBlaster that no source supports. It now says what BF and the guide say.
- **Smaller fixes.** The script shortcut written two ways, style group names that are not literal menu items, a flat Debug-menu claim in the shortcuts table, and an unlabelled Training-only import table.

## What this pass did not do

- **Only BF Sections 4 and 5 were read.** Other Braille Formats rules the Manual relies on (tables, notes, lists, boxes, poetry, alphabetic references) are unchecked, and so are the UEB typeform indicator tiers. They are listed on the verification page.
- **BF2016 errata and updates (March 2024) were not compared.**
- **No rule is checked for the "agency decides" cases.** The Manual says so where BF leaves room for judgment.
- **Chapter-to-chapter contradictions** were checked for the facts that repeat (Alt+X, Page Side, Debug menu, Lines Before, shortcuts). A full read for every possible contradiction was not done.

## New safeguards

- `verification/verified-citations.json` lists the BF sections that were read. The checker fails on any other `§` citation, and on "Sec." style.
- `verification/audit_against_guide.py` repeats the mechanical checks.

## Next

Pass 7 (worked examples) should reuse only numbers and rules confirmed here. For BF rules not yet read, an example should cite none and should say so.
