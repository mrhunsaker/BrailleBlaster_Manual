# Verification test plan

Basis: BrailleBlaster 3.3 User Guide (`aphtech/brailleblaster-docs`). Run these on a real copy of BrailleBlaster 3.3 with NVDA. Use no student-identifying content. For each test record: BrailleBlaster version (Help > About), Windows build, NVDA version, braille display, keys pressed, what NVDA announced, expected result, actual result, pass or fail.

Findings are in `pass1-findings.json`. When a test passes, update `my-book/src/verification.md`.

## A. Menus and keys

| ID | Test | Expected |
| --- | --- | --- |
| A1 | Press each menu access key in turn from the Print View (`Alt+F`, `Alt+E`, `Alt+N`, `Alt+T`, `Alt+V`, `Alt+H`, `Alt+S`, `Alt+A`, `Alt+L`, `Alt+I`, `Alt+M`). Press `Escape` between. | The keys are confirmed. Record only what NVDA announces for each menu. |
| A2 | Press each loadout key in Appendix B, including `Ctrl+Shift+0`. Check the lower right corner of the main window. | The loadout name shows there. |
| A3 | Set the List loadout to 2 levels. Press `Alt+1` and `Alt+2` on two list items. | List 2a and List 2b. |
| A4 | Look for **Tools > Unwrap Element**. Try it on a list container from Breadcrumbs. | Text becomes Body Text, or the item is grayed out. |
| A5 | Look under **Tools** and press ``Ctrl+Shift+` `` in the Print View. Record where the Volume Manager, TOC Builder, T-Page Generator and Alphabetic Reference tools appear. | Not in the guide. Record what you find. |

## B. Settings and output

| ID | Test | Expected |
| --- | --- | --- |
| B1 | Open **Settings > Page Properties** and **Settings > Page Numbers**. | Interpoint is in Page Properties. Page number positions are in Page Numbers. |
| B2 | Open **Settings > Translation Settings**. Choose UEB-UNCONTRACTED. | The Relax Level list becomes available. |
| B3 | Make a two-volume document. Use **File > Export > Save BRF/PEF**. | The guide says one file. Record the dialog, the number of files and their names. |
| B4 | Run `brailleblaster-cli export brf` and `export pef` on a test file, then `--help` and `export --help`. | Exit code 0 and files created. Record whether `ebraille` is listed. |
| B5 | Run an export with a lowercase and a misspelled profile. | The message and exit code in the guide. |
| B6 | Export the same document with and without a relax level through the CLI. | Record whether they differ. |

## C. Dialogs with NVDA

| ID | Test | Expected |
| --- | --- | --- |
| C1 | Open the ASCII Math Hub. Record tab names and announcements. | Operation, Miscellaneous, Relation, Greek, Logical, Grouping, Arrows, Accents, Functions, Special, Examples, Search. |
| C2 | Open the Spatial Math Editor. Make a 3 by 3 matrix, a math template and a number line. | Controls reachable by `Tab`. Record unnamed controls. |
| C3 | Open **Insert > Table**. Make each table type and press `Alt+X` in a cell. | Controls reachable. Six Key works. |
| C4 | Open **Insert > Image Manager**. Insert a placeholder, then update it. | Messages and buttons as in the guide. |
| C5 | Open **Edit > Edit Page Number**. | Tabs match the guide. |
| C6 | Open **Navigate > Bookmarks** and **Insert > Insert Link**. | Windows and tabs match the guide. |
| C7 | Open **Edit > Find...** and test Replace All with a table that holds the search text. | Replace All reports matches in tables and does not change them. |

## D. Import

| ID | Test | Expected |
| --- | --- | --- |
| D1 | Open a Word file with a Title, three heading levels, a floating picture, a picture in its own paragraph, and a List Paragraph list. | Compare with the Manual's import table and the guide's Word list. |
| D2 | Open a Markdown file with a line block, a lone image and a YAML header. | Record the result. |
| D3 | Open a LaTeX file with `\maketitle` and a TikZ picture. | Record the result. |
| D4 | Open an `.xht` file. | Opens directly. |
| D5 | Open a BBX from BrailleBlaster 2.0. | File converted message and "(converted).bbz". |
| D6 | Open a NIMAS file. Use the Production Note Manager and the Book Tree. | As in the guide. |

## E. Screen reader

| ID | Test | Expected |
| --- | --- | --- |
| E1 | Turn Breadcrumbs on and move with `Ctrl+Down`. | Record what NVDA announces. |
| E2 | Open the Braille Preview and read the status line. | Page, line and cell readable. |
| E3 | Apply a style and read it from the Style View. | Style name readable. |

## F. Install and help

| ID | Test | Expected |
| --- | --- | --- |
| F1 | On Windows, find BrailleBlaster in the Start menu. Make a desktop shortcut with target `%LOCALAPPDATA%\Microsoft\WindowsApps\brailleblaster.exe`. | The shortcut opens BrailleBlaster. |
| F2 | Choose **Help > Check For Updates**. Record what it does. | The guide only says it checks for updates. |
| F3 | Press `F1` with no network connection. | The guide opens in the browser from the installed copy. |
| F4 | Look for an Image Describer in the NIMAS menus. | The FAQ says it exists. The 3.3 guide does not describe it. |

## G. Keyboard access (no mouse)

| ID | Test | Expected |
| --- | --- | --- |
| G1 | With only the keyboard, try to reach the **CONTAINER** button in Breadcrumbs. | Record whether it can be reached, and how. |
| G2 | With only the keyboard, try to follow a link in the Print View and to view an image placeholder's image. The guide describes `Ctrl+Click`. | Record any keyboard route. |
| G3 | In **Insert > Image Manager**, select a placeholder with the arrow keys and press `Enter`. | Record whether it works like a double-click. |
| G4 | Use `Shift+F10` for every "context menu" step in the manual. | Record any that do not open the menu the guide describes. |
| G5 | With NVDA, move through a task list, a table and the links list on a manual page. | Record anything that is skipped or unreadable. |

## H. Worked examples

Each worked example in the manual describes an expected result from the 3.3 guide. None has been run in BrailleBlaster. Run each one on a copy, with no student content, and compare the result with the example's **Result** line.

| ID | Example under | Expected |
| --- | --- | --- |
| H1 | Apply heading levels | The result matches the example. Record any difference, and the BrailleBlaster version. |
| H2 | Apply list styles | The result matches the example. Record any difference, and the BrailleBlaster version. |
| H3 | Create a table | The result matches the example. Record any difference, and the BrailleBlaster version. |
| H4 | Flag text as math | The result matches the example. Record any difference, and the BrailleBlaster version. |
| H5 | Build an equation in the ASCII Math Hub | The result matches the example. Record any difference, and the BrailleBlaster version. |
| H6 | Insert a volume break | The result matches the example. Record any difference, and the BrailleBlaster version. |
| H7 | Build a TOC by hand | The result matches the example. Record any difference, and the BrailleBlaster version. |
| H8 | Build T-pages by hand | The result matches the example. Record any difference, and the BrailleBlaster version. |
| H9 | Relax contractions for a learner | The result matches the example. Record any difference, and the BrailleBlaster version. |
| H10 | Correct a translation | The result matches the example. Record any difference, and the BrailleBlaster version. |
| H11 | Add line numbers | The result matches the example. Record any difference, and the BrailleBlaster version. |
| H12 | Add print page numbers | The result matches the example. Record any difference, and the BrailleBlaster version. |
| H13 | Reserve space for a graphic | The result matches the example. Record any difference, and the BrailleBlaster version. |
| H14 | Convert files from the command line | The result matches the example. Record any difference, and the BrailleBlaster version. |
| H15 | Find and replace text | The result matches the example. Record any difference, and the BrailleBlaster version. |
| H16 | Add a transcriber's note | The result matches the example. Record any difference, and the BrailleBlaster version. |

