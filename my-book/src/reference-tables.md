# Reference tables

- [File types](#file-types)
- [Braille standards and profile names](#braille-standards-and-profile-names)
- [Heading formats](#heading-formats)
- [Style names and margins](#style-names-and-margins)
- [List and glossary margins](#list-and-glossary-margins)
- [Table types](#table-types)
- [Style options](#style-options)
- [Page defaults](#page-defaults)
- [Colour cues](#colour-cues)
- [Standards cited](#standards-cited)

## File types

| Type | What it is |
| --- | --- |
| **BBZ** | BrailleBlaster 3.3's default save format. A zipped NIMAS file set that keeps images. |
| **BBX** | The older XML format. 3.3 opens it but no longer saves it. |
| **BRF** | Braille Ready File. Embosser-ready, opens read-only in the Braille Preview. |
| **PEF** | Portable Embosser Format. Holds all volumes. |
| **BRL** | Braille file, opened for preview. |
| **`.ebrl`** | eBraille package. Experimental export. |

## Braille standards and profile names

The **Braille Standard** list in **Settings > Translation Settings** and the `--braille-profile` names are the same. Type profile names in capitals.

| Name | Translation |
| --- | --- |
| `UEB` | UEB, contracted (default) |
| `UEB-UNCONTRACTED` | UEB uncontracted |
| `UEB-PLUS-NEMETH` | UEB with Nemeth |
| `UEB-UNCONTRACTED-PLUS-NEMETH` | UEB uncontracted with Nemeth |
| `EBAE` | EBAE contracted (legacy) |
| `EBAE-UNCONTRACTED` | EBAE uncontracted (legacy) |
| `SPANISH-US` | Spanish US uncontracted |
| `SPANISH-US-CONTRACTED` | Spanish US contracted |
| `CHEROKEE-PLUS-NEMETH` | Cherokee with Nemeth |

## Heading formats

| Style | Format | Margins | Blank lines |
| --- | --- | --- | --- |
| Heading 1 | Centered heading, first level | Variable | Before and after |
| Heading 2 | Cell 5 heading, second level | 5-5 | Before |
| Heading 3 | Cell 7 heading, third level | 7-7 | Before, unless it follows a Heading 2 |

On import: level 1 is Centered, level 2 Cell 5, levels 3 to 6 Cell 7.

## Style names and margins

From Appendix A of the 3.3 User Guide. Margins are indent then runover. "Before and after" means a blank line before and after.

- **Basic.** Blocked Text 1-1 (blank line before). Body Text 3-1 (default). Centered Text. Displayed 3-5. Displayed Blocked Text 3-3. Displayed Body Text 5-3. The last three have a blank line before and after.
- **Numeric.** `1-1` to `11-11`: text starts in the first number's cell, runovers in the second. Chosen from submenus by indent.
- **List.** List 1 (1-3), then List 2a to List 5e. Menus run from 1 to 5 levels. Blank line before and after the whole list.
- **Exercise.** Directions 5-5, Directions 7-5, Exercise 1 (1-3), Exercise 2a to 5e.
- **Poetry.** Poetry 1 (1-3), Poetry 2a to 5e.
- **Caption.** Caption 7-5 (print caption), Description 7-5 (yours, adds TN symbols).
- **Glossary.** Glossary 1 (1-3), Glossary 2a to 5e.
- **Index.** Index 1 (1-3), Index 2a to 5e.
- **Notes.** Footnote 1-3. Incidental Note with Heading 5-5. Incidental Note without a Heading 7-5.
- **Plays.** Prose Play 1-3 and 5-3. Verse Play 1-5 and 3-5. Stage Directions 7-7 and 9-7.
- **Miscellaneous.** Transcriber's Note 7-5. Box, Color Box, Full Box, Full Color Box.

Select the whole text first for Transcriber's Note and the Box styles. The Color Box styles ask for a colour, which appears in transcriber's notes on the top line.

## List and glossary margins

Margins are first line, then runover. For a list *n* levels deep, level *k* has first line cell 2k − 1 and runover cell 2n + 1.

| Depth | Margins by level |
| --- | --- |
| 1 | 1-3 |
| 2 | 1-5, 3-5 |
| 3 | 1-7, 3-7, 5-7 |
| 4 | 1-9, 3-9, 5-9, 7-9 |
| 5 | 1-11, 3-11, 5-11, 7-11, 9-11 |
| 6 | 1-13, 3-13, 5-13, 7-13, 9-13, 11-13 |
| 7 | 1-15, 3-15, 5-15, 7-15, 9-15, 11-15, 13-15 |
| 8 | 1-17, 3-17, 5-17, 7-17, 9-17, 11-17, 13-17, 15-17 |

Rows for 6 to 8 levels follow the same formula. The 3.3 guide's style tables stop at 5 levels, and BrailleBlaster can show up to 8. Body Text is 3-1. Captions, descriptions and Transcriber's Notes are 7-5. Glossary and Index styles use the same margins as lists.

## Table types

| Type | Use |
| --- | --- |
| Auto | BrailleBlaster chooses |
| Simple | Fits the page |
| Listed | Too wide, rows are labelled things |
| Stairstep | Columns form levels |
| Linear | Last resort, heading note up front |

## Style options

| Option | Does |
| --- | --- |
| Don't Split | Keeps selected elements on one braille page |
| Keep With Next | Keeps an element with the next one |
| Lines Before / After | Blank lines. Default 1, so use 2 for one blank line. |
| Double Spaced | Double spacing |
| Skip Number Lines | Keep off the top and/or bottom line |
| Page Side | Left (even) or Right (odd) page |
| New Pages Before / After | Move to a new page |
| Edit > Set Cell Position | Start a line in a chosen cell |

## Page defaults

11.5 by 11 inches. Margins: top and bottom 0.5, left 1.25, right 0.48. The guide does not state the default cells per line or lines per page. Read them from the Braille Preview, and the page settings from **Settings > Page Properties**.

## Colour cues

| Colour | Meaning |
| --- | --- |
| Bright pink in the Print View | Text flagged as math |
| Green in the Print View | Change Translation: Uncontracted |
| Purple in the Print View | Change Translation: Direct |
| Light pink in the Print View | Script emphasis |
| Blue and underlined in the Print View | A link |
| An asterisk beside a style name in the Style View | The element holds an image |

## Standards cited

- **BF2016:** [*Braille Formats: Principles of Print-to-Braille Transcription* (2016)](https://www.brailleauthority.org/formats/formats2016.html), Braille Authority of North America (BANA). BANA also publishes errata and updates approved in March 2024. Check them for rules that have been clarified.
- **UEB:** *The Rules of Unified English Braille*, Third Edition (2024), International Council on English Braille (ICEB).
- **GSTG:** *Guidelines and Standards for Tactile Graphics* (2022), BANA.
- **BrailleBlaster 3.3 User Guide:** the program's own guide, with the style tables in Appendix A. See [the online BrailleBlaster 3.3 User Guide](https://aphtech.github.io/brailleblaster-docs/).

This manual cites a section of BF2016 only where that section was read in BANA's web edition. The sections cited are listed in `verification/verified-citations.json`, and the checker fails on any other section number. Where a rule leaves room for judgment, the task says so and leaves the decision to your agency's style sheet.

Report a problem with this page: [open a GitHub issue form for this page](https://github.com/mrhunsaker/BrailleBlaster_Manual/issues/new?title=Problem%20on%20page%3A%20Reference%20tables&body=Page%3A%20reference-tables.md%0ATask%20or%20section%3A%0ABrailleBlaster%20version%20%28Help%20%3E%20About%29%3A%0AWhat%20I%20expected%3A%0AWhat%20happened%3A%0A%0ADo%20not%20include%20student%20information.). It opens outside this manual. Do not put student information in it.
