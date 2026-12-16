# Troubleshooting

Find the symptom, apply the fix, and check the Braille View. Imports lose content **silently**, so compare with the source.

**Safe habits that prevent most problems:** work from a copy, save a dated copy before any large Replace All, look at the Braille View after each change, and emboss one test page before a long job.

- [Import problems](#import-problems)
- [Structure and style problems](#structure-and-style-problems)
- [Emphasis problems](#emphasis-problems)
- [Math problems](#math-problems)
- [Translation problems](#translation-problems)
- [Notes and image problems](#notes-and-image-problems)
- [Page, volume, and front matter problems](#page-volume-and-front-matter-problems)
- [Output and workflow problems](#output-and-workflow-problems)

## Import problems

- **A picture and its caption are gone.** Cause: A picture alone in its paragraph is dropped. Fix: Put the picture inside a sentence or with its caption text. Count figures.
- **A Markdown file will not import.** Cause: A line block (lines starting with a vertical bar) fails the conversion. Fix: End each line with a backslash.
- **Title, author and date are missing (LaTeX, Markdown).** Cause: Metadata is ignored. Fix: Build the title page yourself.
- **A document title is body text.** Cause: The Word Title style is not a heading. Fix: Use Heading 1, or apply the heading in BrailleBlaster.
- **A text file is hundreds of one-line paragraphs.** Cause: Each non-blank line becomes a paragraph. Fix: [Clean a text file](source-prep.md#clean-a-text-file) first.
- **A struck-out word is not struck out.** Cause: Strikethrough is dropped. Fix: Mark it another way, with a note.
- **`H~2~O` shows as `H_2O`.** Cause: Scripts become literal outside math. Fix: Use a math expression.
- **A sentence is broken around a code word.** Cause: Inline code becomes its own block. Fix: Remove the code style or fix after import.
- **A style named `3-1` has no effect.** Cause: `.odt` is read without style names. Fix: Save as `.docx`.
- **Four heading levels all look alike below level two.** Cause: Levels 3 to 6 all become Cell 7. Fix: [Decide the mapping](emphasis-and-styles.md#apply-heading-levels).
- **A TikZ drawing vanished.** Cause: TikZ is silently dropped. Fix: Ask for a description and add a note.
- **EPUB chapters out of order.** Cause: The package spine sets the order. Fix: Read the spine and fix the source.
- **A file opens but the structure is flat.** Cause: The source has no real structure. Fix: Fix styles in BrailleBlaster, or ask for a better source.
- **An XML file does not behave like NIMAS.** Cause: General XML is not NIMAS. Fix: Find what its tags mean, or [convert to HTML](open-and-import.md#convert-to-html-first).
- **A publisher note appears in the body.** Cause: NIMAS production note. Fix: Review with the Production Note Manager.
- **Headings look wrong after a Word import.** Cause: Source used bold or large text, not heading styles. Fix: Correct the styles, or fix the source.

## Structure and style problems

- **Pasted text has no formatting.** Cause: Pasted text arrives as Body Text. Fix: Apply styles and emphasis.
- **A style gives odd margins.** Cause: Wrong style or level. Fix: Check Breadcrumbs, then Appendix A of the User Guide. Do not type spaces.
- **Indents and spacing made with spaces.** Cause: Spaces used instead of a style. Fix: Apply the style and delete the spaces.
- **A list or box covers too little or too much.** Cause: Container did not wrap the full extent. Fix: Select **CONTAINER** in Breadcrumbs, apply **Body Text**, then reapply the style.
- **Only part of a list returned to Body Text.** Cause: Whole container not selected. Fix: Select **CONTAINER** so everything is highlighted, then apply Body Text.
- **A deeply nested list runs out of levels.** Cause: Style levels default to five. Fix: **Styles > Configure > Style Levels**.
- **A "list" is really one sentence.** Cause: Bullets added by an earlier editor. Fix: Join it into a paragraph.
- **A list item at the wrong level.** Cause: Wrong level applied. Fix: Apply the right level and check margins.
- **A Box on decoration.** Cause: "Set off in print" read as "a box". Fix: Use a box only for a real, meaningful one.
- **A heading in the wrong style.** Cause: Print level mapped inconsistently. Fix: Fix the heading map and apply it throughout.
- **A poem as prose.** Cause: Line breaks treated as wrapping. Fix: Apply a poetry style.
- **A heading stranded at the bottom of a page.** Cause: Nothing ties it to the next element. Fix: **Keep With Next**.
- **A Simple table wider than the page.** Cause: Total Width not checked. Fix: Use Listed, Stairstep or Linear with a note.

## Emphasis problems

- **Bold on every heading.** Cause: Print bold copied. Fix: Remove it. The style says it.
- **Bold on glossary entry words.** Cause: Print bold kept. Fix: **Remove Emphasis from Alphabetic Reference Entry Words**, then restore what is needed.
- **A defined term lost its bold.** Cause: Meaningful emphasis removed. Fix: Restore it.
- **Highlighting dropped though the teacher refers to it.** Cause: Treated as decoration. Fix: A transcriber-defined typeform, listed on the Special Symbols page.
- **Emphasis leaks into the next word.** Cause: Selection one character too long. Fix: Select exactly the emphasised text.

## Math problems

- **An equation reads as prose.** Cause: Not flagged. Fix: Select it and press `Ctrl+M`.
- **A compound-word hyphen is a minus sign.** Cause: Too much text flagged. Fix: Remove the flag from prose.
- **Inserted equation is not pink.** Cause: Not flagged after insertion. Fix: Check the Print View and flag it.
- **Spaces typed in ASCII Math are missing from braille.** Cause: In 3.3 spaces only separate symbols. Fix: Type a backslash and a space (`\ `) where a space is wanted.
- **A matrix or system is misaligned.** Cause: Spaces used. Fix: Rebuild it in the Spatial Math Editor.
- **Two math codes in one document.** Cause: Nemeth and UEB Technical indicators mixed. Fix: Use one family, set by the student's code.
- **An equation is a picture.** Cause: The source stored math as an image. Fix: Retype it and ask for MathML or LaTeX.
- **LaTeX math is wrong.** Cause: A package or command not understood. Fix: Convert to HTML first and re-check.
- **LaTeX braces misread, `x^n+1` for `x^{n+1}`.** Cause: Exponent grouping misread. Fix: Read the braces.

## Translation problems

- **The **Relax Level** list is dimmed.** Cause: Braille Standard is not uncontracted. Fix: Choose **UEB-UNCONTRACTED** or **UEB-UNCONTRACTED-PLUS-NEMETH**.
- **Code has contractions.** Cause: The Relaxer works on the whole document. Fix: Use **Change Translation** on the passage.
- **A symbol shows as a name inside notes.** Cause: No braille defined for the character. Fix: **Define New Character** in Correct Braille Translation.
- **A student's name was saved globally.** Cause: **Save Translation Globally** sends it to APH. Fix: Save locally and delete the entry.
- **Print text comes out as braille cells, or the reverse.** Cause: Six Key Mode is on or off. Fix: Press `Alt+X` and check the state.
- **Six Key Mode does nothing.** Cause: Keyboard may not register several keys at once. Fix: Try another keyboard.

## Notes and image problems

- **Print caption and your description look alike.** Cause: Both used Caption. Fix: Caption for print, **Description** for yours.
- **Note indicators typed by hand in a Description.** Cause: The style already adds them. Fix: Delete the typed indicators.
- **Description covers only part of the text.** Cause: Whole item not selected first. Fix: Select the entire item, then apply.

## Page, volume, and front matter problems

- **Edits to a T-page are lost.** Cause: Made in the Print View, then the generator reopened. Fix: Edit inside the generator.
- **The TOC disagrees with the volumes.** Cause: TOC built before volume breaks. Fix: Break the volumes first, then rebuild the TOC.
- **Running head collides with the page number.** Cause: Too long for the longest number. Fix: Shorten it.
- **Print and braille page numbers confused.** Cause: Not kept apart. Fix: Check with the Braille Preview's three page types.
- **A page number with letters is not found in the TOC.** Cause: The tool does not find numbers like C13. Fix: Use the **Page Number** tool by hand.
- **Too many volumes.** Cause: Size not estimated. Fix: [Measure the ratio](output-and-embossing.md#estimate-size-and-volumes).
- **Page Break does nothing.** Cause: No text after the cursor. Fix: Put the cursor before some text.

## Output and workflow problems

- **Braille on the wrong paper layout.** Cause: Page Properties do not match paper. Fix: Set **Settings > Page Properties** before transcribing.
- **Lines wrap wrongly on paper.** Cause: Embosser settings differ from Page Properties. Fix: Match them, then test emboss.
- **Nothing embosses.** Cause: Power, connection, wrong profile or device. Fix: Check the device, then the profile.
- **Wrong thing sent to the embosser.** Cause: **File > Print** sends the Print View. Fix: Use **File > Emboss** (`Ctrl+E`).
- **Fix lost on next export.** Cause: A BRF was edited by hand. Fix: Fix the BBZ and export again.
- **`brailleblaster-cli` not found.** Cause: Launcher folder not on `PATH`. Fix: Use the full path, or add the folder.
- **An export prints the licence message and converts nothing.** Cause: License not accepted yet. Fix: Start BrailleBlaster once, accept, rerun.
- **`No Braille profile of '...' exists.`.** Cause: Name misspelled or not in capitals. Fix: Use a name from [the profile table](reference-tables.md#braille-standards-and-profile-names).
- **A command-line export printed nothing.** Cause: Success prints nothing. Fix: Check the exit code and the output file.
- **An export overwrote an earlier BRF.** Cause: Existing files are replaced without warning. Fix: Use separate output folders and versioned names.
- **Replace All damaged the text.** Cause: Whole Word not ticked. Fix: Press `Ctrl+Z` once to undo it. Test with Find first. Use Whole Word and Match Case.
- **Replace All did not change a table.** Cause: Replace never changes table text. Fix: Edit it in the Table Editor.
- **Find misses a phrase.** Cause: Find does not search across two paragraphs or blocks. Fix: Search for one piece at a time.
- **Unwrap Element is grayed out.** Cause: Not every container can be unwrapped. Fix: Apply **Body Text** or another style instead.
- **A pasted BrailleBlaster paragraph took another style.** Cause: The pasted paragraph takes the style of the first paragraph you copied. Fix: Reapply the style you want.
- **The wrong file is current.** Cause: `FINAL`, `FINAL2`, `(copy)`. Fix: Use version numbers and folders.
- **An exception pop-up appeared.** Cause: Software error. Fix: Revert to last save and use **Send Report**.

Further reading in the Training course (on GitHub, outside this manual): [Troubleshooting reference](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/reference/troubleshooting.md) and [Lesson 53, Error Gallery](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/53-error-gallery.md).

Report a problem with this page: [open a GitHub issue form for this page](https://github.com/mrhunsaker/BrailleBlaster_Manual/issues/new?title=Problem%20on%20page%3A%20Troubleshooting&body=Page%3A%20troubleshooting.md%0ATask%20or%20section%3A%0ABrailleBlaster%20version%20%28Help%20%3E%20About%29%3A%0AWhat%20I%20expected%3A%0AWhat%20happened%3A%0A%0ADo%20not%20include%20student%20information.). It opens outside this manual. Do not put student information in it.
