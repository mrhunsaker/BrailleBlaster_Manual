# Verification status

**Status: checked against the BrailleBlaster 3.3 User Guide. Live application and screen-reader testing is pending.**

The procedures in this manual follow the BrailleBlaster 3.3 User Guide, including its appendices and the command-line appendix. The source is APH's documentation repository (`aphtech/brailleblaster-docs`), reviewed at the commit "Merge pull request #3 from aphtech/document-3.3.0-review-fixes" of December 4, 2026. The latest online copy is at [the online BrailleBlaster 3.3 User Guide](https://aphtech.github.io/brailleblaster-docs/).

Nothing has been run in a live copy of BrailleBlaster with NVDA. A menu path or shortcut in this manual is not proof of how a screen reader announces it. **Do not call a procedure screen-reader tested until it has been completed on a named setup and recorded.**

## Status by page

<!-- BEGIN STATUS -->

Checked in 2026-12. "Live test" says whether someone has run the page in BrailleBlaster with NVDA. Nobody has yet unless a date is shown.

- **Install, start, update, and get help.** Checked against: APH website Download, System Requirements and FAQ pages; 3.3 guide Help section. Live test: not yet tested. Not yet confirmed: The Windows shortcut target and Start menu steps, taken from the APH FAQ; What Help > Check For Updates does after it finds an update.
- **Interface, navigation, and files.** Checked against: 3.3 guide. Live test: not yet tested. Not yet confirmed: The Debug menu and its tools, which come from the Training and are not in the 3.3 guide; A keyboard route for Ctrl+Click on a link.
- **Open and import a source file.** Checked against: 3.3 guide for opening files, Word lists, NIMAS and earlier versions. Live test: not yet tested. Not yet confirmed: The import table rows for headings, Title, Quote, strikethrough, images and metadata, which come from the Training.
- **Prepare and inspect a source file.** Checked against: Not applicable. Practice advice and the documentation of other programs. Live test: not yet tested. Not yet confirmed: The command-line recipes for Word, PDF and text files have not been run for this manual.
- **Emphasis, styles, headings, and lists.** Checked against: 3.3 guide including Appendix A; Braille Formats 2016 Sections 4 and 5. Live test: not yet tested. Not yet confirmed: A keyboard route to the Breadcrumbs CONTAINER button; Whether Tools > Unwrap Element exists in 3.3, because the Training says it was removed; Braille Formats rules outside Sections 4 and 5.
- **Page control, page numbers, and line numbers.** Checked against: 3.3 guide. Live test: not yet tested. Not yet confirmed: nothing listed.
- **Math.** Checked against: 3.3 guide. Live test: not yet tested. Not yet confirmed: nothing listed.
- **Translation, corrections, and editing tools.** Checked against: 3.3 guide. Live test: not yet tested. Not yet confirmed: Whether a command-line export applies a Contraction Relaxer level.
- **Tables, images, and transcriber's notes.** Checked against: 3.3 guide. Live test: not yet tested. Not yet confirmed: A keyboard route in the Image Manager and for viewing an image; Braille Formats rules for tables and notes, which were not read.
- **Volumes, table of contents, and T-pages.** Checked against: Not in the 3.3 guide. Steps come from the January 2021 guide, as summarized in the Training. Live test: not yet tested. Not yet confirmed: The whole chapter: where the tools are, their dialogs, and their steps.
- **Page setup, output, and embossing.** Checked against: 3.3 guide including Appendix C and the command-line appendix. Live test: not yet tested. Not yet confirmed: The eBraille export and the ebraille command, which come from the Training; What Save BRF/PEF produces for a document with volumes.
- **Proofreading and quality checks.** Checked against: 3.3 guide for the Braille Preview and error reports; the rest is practice advice. Live test: not yet tested. Not yet confirmed: nothing listed.
- **Managing a job.** Checked against: Practice advice. Save Translation Globally checked against the 3.3 guide. Live test: not yet tested. Not yet confirmed: Braille Formats rules for transcriber's notes and tables, which were not read.
- **Accessibility and keyboard use.** Checked against: 3.3 guide; the maintainer confirmed the menu keys. Live test: not yet tested. Not yet confirmed: What NVDA announces for any dialog; The NVDA browse-mode keys on this site.
- **Shortcuts and menus.** Checked against: 3.3 guide Appendix B, checked by script. Live test: not yet tested. Not yet confirmed: The Debug menu row and the Volume Manager, TOC Builder and T-Page Generator row, which come from the Training and are not in the 3.3 guide.
- **Reference tables.** Checked against: 3.3 guide Appendix A; Braille Formats 2016 Sections 4 and 5. Live test: not yet tested. Not yet confirmed: nothing listed.
- **Quick-reference cards.** Checked against: The tasks they link to; fit measured with LibLouis and WeasyPrint. Live test: not yet tested. Not yet confirmed: Fit on a real embosser page in BrailleBlaster.

<!-- END STATUS -->

## Checked against APH's website

The Download, System Requirements and FAQ pages at brailleblaster.org were read for installation, requirements and licensing. Where they differ from the 3.3 guide, the manual follows the guide, and notes the difference:

- **Java.** The requirements page says Java 15 or higher for the zip archive. The 3.3 command-line guide says Java 25 or later. The manual says 25 or later.
- **Double spacing.** The FAQ names the option **Styles > Misc > Double Line**. The 3.3 guide names it **Styles > Options > Double Spaced**. The manual follows the guide.
- **Image Describer.** The FAQ says it exists. The 3.3 guide does not describe it. The manual lists it as not covered.

## Checked against Braille Formats 2016

The Manual cites *Braille Formats 2016* in a few places. BANA's web edition was read for **Section 4 (Headings)** and **Section 5 (Typeforms)**, and the sections cited are listed in `verification/verified-citations.json`. Heading mapping, the keep-or-ignore rules for emphasis, and the Cell 5 and Cell 7 rules follow that text.

Not checked against Braille Formats: tables (Section 11), notes (Section 16), lists (Section 8), boxes (Section 7), poetry (Section 13), alphabetic references (Section 21), transcriber-generated pages (Section 2) and transcriber's notes (Section 3). The UEB typeform indicator levels (one word, two words, three or more) come from the Training and were not checked against the UEB rulebook. BANA also published errata and updates to Braille Formats 2016 in March 2024, which were not compared. Where the Manual gives a rule from one of these areas, check it against the standard and your agency's style sheet.

## Checked against the 3.3 guide

These agree with the guide:

- Views, toolbar, font and icon size, Braille Preview, Go To Page, element navigation, bookmarks and links.
- File types opened and saved (BBZ default, BBX opened only), working with up to 10 documents, `F6` and `Shift+F6`.
- Translation Settings, the Braille Standard list, the Contraction Relaxer levels, Page Numbers and Page Properties (with interpoint) settings, Running Head.
- Printing, embosser fields, the manufacturer and model lists, advanced embosser options, and the Appendix C recommended values.
- Tables (all four types, options, notes), line numbers, math (ASCII Math Hub tabs, Nemeth and numeric passage indicators, matrices, templates, grids, number lines), image placeholders.
- Styles, Style Options, loadouts and their shortcuts, Appendix A style names and margins, page number tools, emphasis, Six Key Mode, Change Translation, Correct Braille Translation, Find and Replace (including formatting), NIMAS production notes and Book Tree, Help menu.
- All shortcuts in Appendix B, and the whole command-line appendix.

## Where this manual follows the guide and the Training disagrees

- **Unwrap Element.** The guide documents **Tools > Unwrap Element**, which can be grayed out. The Training says it no longer exists. The manual follows the guide, with the Body Text method as the fallback.
- **Spell check (`F7`).** The guide documents none. The manual no longer teaches it.
- **Tools > Convert to Print Page Number, Edit > Paste as Math.** Not in the guide. Removed.
- **Exception pop-up.** The guide's buttons are **Send Report** and **Don't Send Report**.
- **Import file extension.** `.xht` files open directly, so they need no renaming.
- **Menu names.** The Find command is **Edit > Find...**.

## Confirmed by the maintainer

- The menu access keys: `Alt+F` File, `Alt+E` Edit, `Alt+N` Navigate, `Alt+T` Tools, `Alt+V` View, `Alt+H` Help, `Alt+S` Settings, `Alt+A` Emphasis, `Alt+L` Styles, `Alt+I` Insert, `Alt+M` Math. They are standard and built into BrailleBlaster. The 3.3 guide does not list them, but they are correct.

## Only in the Training, not in the guide

These are marked in the manual and should be tested before use:

- The **Volume Manager, TOC Builder and T-Page Generator**, the Alphabetic Reference tools, and the hidden **Debug** menu. The 3.3 guide does not describe them. The Training took their steps from the January 2021 guide, so they may be out of date. APH's website lists "Split books into volumes" as a feature.
- The eBraille export and the `ebraille` command. The guide lists only `brf` and `pef`.
- Import details from the Training's reading of the conversion code: the Word Title style, the **BB Empty Paragraph** style, the margin-style naming rule, dropped lone images, and ignored metadata.
- Preparation of source files, job management, and the decision guides, which are practice advice and not program behaviour.

## Test before you rely on it

1. Whether **Tools > Unwrap Element** exists on your build.
2. Where the Volume Manager, TOC Builder, T-Page Generator and Alphabetic Reference tools are: **Tools** or **Debug**.
3. Dialog field order and accessible names for the ASCII Math Hub, Spatial Math Editor, Table Editor, Page Number Dialog and Image Manager.
4. What **File > Export > Save BRF/PEF** produces for a document with volumes. The guide says one file.
5. Whether a command-line export applies a Contraction Relaxer level.
6. File-import results for Word, Markdown, LaTeX and EPUB.
7. NVDA announcements, braille display behaviour and focus order.

A step-by-step script is in the repository at `verification/test-plan.md`.

## Record a test

For each task you test, note: BrailleBlaster version, Windows build, NVDA version, braille display, the keys you pressed, what NVDA announced, what you expected, what happened, and pass or fail. Use no student-identifying content.

## Report an accessibility problem

If a toolbar button has no accessible name, do not teach it as reliable. Use its menu item, and report it with the exact steps. If a task needs a mouse, say so and give the keyboard route you found.

> [!WARNING]
> Do not describe a procedure as "screen-reader tested" until it has been completed on the named setup and recorded.

## Corrections

Send corrections with the task, your BrailleBlaster version and operating system, what the manual says, what you saw, and your screen reader if it matters. See the repository's `CONTRIBUTING.md`.

Report a problem with this page: [open a GitHub issue form for this page](https://github.com/mrhunsaker/BrailleBlaster_Manual/issues/new?title=Problem%20on%20page%3A%20Verification%20status&body=Page%3A%20verification.md%0ATask%20or%20section%3A%0ABrailleBlaster%20version%20%28Help%20%3E%20About%29%3A%0AWhat%20I%20expected%3A%0AWhat%20happened%3A%0A%0ADo%20not%20include%20student%20information.). It opens outside this manual. Do not put student information in it.
