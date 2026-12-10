# Reference tables

- [File types](#file-types)
- [Braille standards and profile names](#braille-standards-and-profile-names)
- [Heading formats](#heading-formats)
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

| Format | Placement | Blank lines |
| --- | --- | --- |
| Centered | Centered | One before, one after |
| Cell 5 | Blocked at cell 5 | One before, usually none after |
| Cell 7 | Blocked at cell 7 | One before, none after a Cell 5 |

On import: level 1 is Centered, level 2 Cell 5, levels 3 to 6 Cell 7.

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

Body Text is 3-1. Captions, descriptions and Transcriber's Notes are 7-5. Glossary and Index styles use the same margins as lists.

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

11.5 by 11 inches. Margins: top and bottom 0.5, left 1.25, right 0.48. About 40 cells by 25 lines. Read the real values from **Settings > Page Properties**.

## Colour cues

| Colour | Meaning |
| --- | --- |
| Bright pink in the Print View | Text flagged as math |
| Green in the Braille View | Change Translation: Uncontracted |
| Purple in the Print View | Change Translation: Direct |

## Standards cited

- **BF2016:** *Braille Formats: Principles of Print-to-Braille Transcription* (2016), Braille Authority of North America.
- **UEB3:** *The Rules of Unified English Braille*, 3rd ed. (2024), International Council on English Braille.
- **GSTG:** *Guidelines and Standards for Tactile Graphics* (2022), BANA.
- BrailleBlaster User Guide: `F1`. Appendix A lists style margins and spacing.
