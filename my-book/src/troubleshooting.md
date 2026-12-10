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

| What you see | Cause | Fix |
| --- | --- | --- |
| A picture and its caption are gone | A picture alone in its paragraph is dropped | Put the picture inside a sentence or with its caption text. Count figures. |
| A Markdown file will not import | A line block (lines starting with a vertical bar) fails the conversion | End each line with a backslash |
| Title, author and date are missing (LaTeX, Markdown) | Metadata is ignored | Build the title page yourself |
| A document title is body text | The Word Title style is not a heading | Use Heading 1, or apply the heading in BrailleBlaster |
| A text file is hundreds of one-line paragraphs | Each non-blank line becomes a paragraph | [Unwrap it](source-prep.md#clean-a-text-file) first |
| A struck-out word is not struck out | Strikethrough is dropped | Mark it another way, with a note |
| `H~2~O` shows as `H_2O` | Scripts become literal outside math | Use a math expression |
| A sentence is broken around a code word | Inline code becomes its own block | Remove the code style or fix after import |
| A style named `3-1` has no effect | `.odt` is read without style names | Save as `.docx` |
| Four heading levels all look alike below level two | Levels 3 to 6 all become Cell 7 | [Decide the mapping](emphasis-and-styles.md#apply-heading-levels) |
| A TikZ drawing vanished | TikZ is silently dropped | Ask for a description and add a note |
| EPUB chapters out of order | The package spine sets the order | Read the spine and fix the source |
| A file opens but the structure is flat | The source has no real structure | Fix styles in BrailleBlaster, or ask for a better source |
| An XML file does not behave like NIMAS | General XML is not NIMAS | Find what its tags mean, or [convert to HTML](open-and-import.md#convert-to-html-first) |
| A publisher note appears in the body | NIMAS production note | Review with the Production Note Manager |
| Headings look wrong after a Word import | Source used bold or large text, not heading styles | Correct the styles, or fix the source |

## Structure and style problems

| What you see | Cause | Fix |
| --- | --- | --- |
| Pasted text has no formatting | Pasted text arrives as Body Text | Apply styles and emphasis |
| A style gives odd margins | Wrong style or level | Check Breadcrumbs, then Appendix A of the User Guide. Do not type spaces. |
| Indents and spacing made with spaces | Spaces used instead of a style | Apply the style and delete the spaces |
| A list or box covers too little or too much | Container did not wrap the full extent | Click **CONTAINER** in Breadcrumbs, apply **Body Text**, then reapply the style |
| Only part of a list returned to Body Text | Whole container not selected | Click **CONTAINER** so everything is highlighted, then apply Body Text |
| A deeply nested list runs out of levels | Style levels default to five | **Styles > Configure > Style Levels** |
| A "list" is really one sentence | Bullets added by an earlier editor | Join it into a paragraph |
| A list item at the wrong level | Wrong level applied | Apply the right level and check margins |
| A Box on decoration | "Set off in print" read as "a box" | Use a box only for a real, meaningful one |
| A heading in the wrong style | Print level mapped inconsistently | Fix the heading map and apply it throughout |
| A poem as prose | Line breaks treated as wrapping | Apply a poetry style |
| A heading stranded at the bottom of a page | Nothing ties it to the next element | **Keep With Next** |
| A Simple table wider than the page | Total Width not checked | Use Listed, Stairstep or Linear with a note |

## Emphasis problems

| What you see | Cause | Fix |
| --- | --- | --- |
| Bold on every heading | Print bold copied | Remove it. The style says it. |
| Bold on glossary entry words | Print bold kept | **Remove Emphasis from Alphabetic Reference Entry Words**, then restore what is needed |
| A defined term lost its bold | Meaningful emphasis removed | Restore it |
| Highlighting dropped though the teacher refers to it | Treated as decoration | A transcriber-defined typeform, listed on the Special Symbols page |
| Emphasis leaks into the next word | Selection one character too long | Select exactly the emphasised text |

## Math problems

| What you see | Cause | Fix |
| --- | --- | --- |
| An equation reads as prose | Not flagged | Select it and press `Ctrl+M` |
| A compound-word hyphen is a minus sign | Too much text flagged | Remove the flag from prose |
| Inserted equation is not pink | Not flagged after insertion | Check the Print View and flag it |
| Spaces typed in ASCII Math are missing from braille | In 3.3 spaces only separate symbols | Type a backslash and a space (`\ `) where a space is wanted |
| A matrix or system is misaligned | Spaces used | Rebuild it in the Spatial Math Editor |
| Two math codes in one document | Nemeth and UEB Technical indicators mixed | Use one family, set by the student's code |
| An equation is a picture | The source stored math as an image | Retype it and ask for MathML or LaTeX |
| LaTeX math is wrong | A package or command not understood | Convert to HTML first and re-check |
| LaTeX braces misread, `x^n+1` for `x^{n+1}` | Exponent grouping misread | Read the braces |

## Translation problems

| What you see | Cause | Fix |
| --- | --- | --- |
| The **Relax Level** list is dimmed | Braille Standard is not uncontracted | Choose **UEB-UNCONTRACTED** or **UEB-UNCONTRACTED-PLUS-NEMETH** |
| Code has contractions | The Relaxer works on the whole document | Use **Change Translation** on the passage |
| A symbol shows as a name inside notes | No braille defined for the character | **Define New Character** in Correct Braille Translation |
| A student's name was saved globally | **Save Translation Globally** sends it to APH | Save locally and delete the entry |
| Print text comes out as braille cells, or the reverse | Six Key Mode is on or off | Press `Alt+X` and check the state |
| Six Key Mode does nothing | Keyboard may not register several keys at once | Try another keyboard |

## Notes and image problems

| What you see | Cause | Fix |
| --- | --- | --- |
| Print caption and your description look alike | Both used Caption | Caption for print, **Description** for yours |
| Note indicators typed by hand in a Description | The style already adds them | Delete the typed indicators |
| Description covers only part of the text | Whole item not selected first | Select the entire item, then apply |

## Page, volume, and front matter problems

| What you see | Cause | Fix |
| --- | --- | --- |
| Edits to a T-page are lost | Made in the Print View, then the generator reopened | Edit inside the generator |
| The TOC disagrees with the volumes | TOC built before volume breaks | Break the volumes first, then rebuild the TOC |
| Running head collides with the page number | Too long for the longest number | Shorten it |
| Print and braille page numbers confused | Not kept apart | Check with the Braille Preview's three page types |
| A page number with letters is not found in the TOC | The tool does not find numbers like C13 | Use the **Page Number** tool by hand |
| Too many volumes | Size not estimated | [Measure the ratio](output-and-embossing.md#estimate-size-and-volumes) |
| Page Break does nothing | No text after the cursor | Put the cursor before some text |

## Output and workflow problems

| What you see | Cause | Fix |
| --- | --- | --- |
| Braille on the wrong paper layout | Page Properties do not match paper | Set **Settings > Page Properties** before transcribing |
| Lines wrap wrongly on paper | Embosser settings differ from Page Properties | Match them, then test emboss |
| Nothing embosses | Power, connection, wrong profile or device | Check the device, then the profile |
| Wrong thing sent to the embosser | **File > Print** sends the Print View | Use **File > Emboss** (`Ctrl+E`) |
| Fix lost on next export | A BRF was edited by hand | Fix the BBZ and export again |
| `brailleblaster-cli` not found | Launcher folder not on `PATH` | Use the full path, or add the folder |
| An export prints the licence message and converts nothing | License not accepted yet | Start BrailleBlaster once, accept, rerun |
| `No Braille profile of '...' exists.` | Name misspelled or not in capitals | Use a name from [the profile table](reference-tables.md#braille-standards-and-profile-names) |
| A command-line export printed nothing | Success prints nothing | Check the exit code and the output file |
| An export overwrote an earlier BRF | Existing files are replaced without warning | Use separate output folders and versioned names |
| Replace All damaged the text | Whole Word not ticked | Test with Find first. Use Whole Word and Match Case. |
| The wrong file is current | `FINAL`, `FINAL2`, `(copy)` | Use version numbers and folders |
| An exception pop-up appeared | Software error | Revert to last save and use **Tell APH About This Error** |

Further reading: Training [Troubleshooting](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/reference/troubleshooting.md) and [Lesson 53](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/53-error-gallery.md).
