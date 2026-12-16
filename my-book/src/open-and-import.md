# Open and import a source file

An import is a starting point, not a finished transcription. A file that opens without an error can still have lost structure, and some losses are silent. Every task here ends with the same review. See [Review any import](#review-any-import).

**Tasks in this chapter**

- [Open a file](#open-a-file)
- [Choose the import path](#choose-the-import-path)
- [Open a Word or ODT file](#open-a-word-or-odt-file)
- [Open Markdown, HTML, or plain text](#open-markdown-html-or-plain-text)
- [Open LaTeX](#open-latex)
- [Open general XML](#open-general-xml)
- [Open a NIMAS file](#open-a-nimas-file)
- [Open an EPUB](#open-an-epub)
- [Open a file from an earlier BrailleBlaster](#open-a-file-from-an-earlier-brailleblaster)
- [Open a PDF or a scan](#open-a-pdf-or-a-scan)
- [Review any import](#review-any-import)
- [Know what an import keeps and loses](#know-what-an-import-keeps-and-loses)
- [Convert to HTML first](#convert-to-html-first)

## Open a file

**Also called:** import, load a document

1. Go to **File > Open** (`Ctrl+O`).
2. Choose the file and activate **Open**.
3. Look at the Print View, the Style View and the Breadcrumbs before you edit anything.

**Accepted types:** BBX, BBZ, BRF (preview only), BRL, Word `.docx`, EPUB3, HTML and XHTML (including `.xht`), Markdown, OpenDocument `.odt`, LaTeX `.tex`, plain text, and NIMAS XML or ZIP.

**Check:** the document is in the Print View and the Style View shows a style for every element.

**Watch out:** the extension is not the whole story. A `.docx` made in Word, in Google Docs and by a LaTeX tool can import differently. A `.xml` file is not automatically NIMAS.

**Related:** [Choose the import path](open-and-import.md#choose-the-import-path), [Review any import](open-and-import.md#review-any-import), [Convert to HTML first](open-and-import.md#convert-to-html-first), [Convert a file with Pandoc](source-prep.md#convert-a-file-with-pandoc)

## Choose the import path

**Also called:** which format, what file type, import options

- **A NIMAS file or zip:** [Open a NIMAS file](#open-a-nimas-file). This is the richest source.
- **A Word file built with real styles:** [Open a Word or ODT file](#open-a-word-or-odt-file). Save as `.docx`, not `.odt`, if you have a choice.
- **A Word file that only looks formatted:** Ask for a better file, or rebuild the structure after opening. See [Repair a flat document](#repair-a-flat-document).
- **Markdown, HTML or LaTeX:** [Open Markdown, HTML, or plain text](#open-markdown-html-or-plain-text) or [Open LaTeX](#open-latex).
- **An EPUB:** [Open an EPUB](#open-an-epub).
- **A BBX or BBZ from BrailleBlaster 1.x or 2.0:** [Open a file from an earlier BrailleBlaster](#open-a-file-from-an-earlier-brailleblaster).
- **General XML, not NIMAS:** [Open general XML](#open-general-xml).
- **A PDF or a scan:** [Open a PDF or a scan](#open-a-pdf-or-a-scan). BrailleBlaster cannot read PDFs.
- **Plain text:** [Open Markdown, HTML, or plain text](#open-markdown-html-or-plain-text). Unwrap hard-wrapped lines first.
- **Something unusual or unsupported:** [Convert to HTML first](#convert-to-html-first).

For the full set of questions, see the [import decision tree](decision-guides.md#which-import-path).

**Related:** [Open a file](open-and-import.md#open-a-file), [Review any import](open-and-import.md#review-any-import), [Convert to HTML first](open-and-import.md#convert-to-html-first), [Convert a file with Pandoc](source-prep.md#convert-a-file-with-pandoc)

## Open a Word or ODT file

**Also called:** docx, Word document, OpenDocument

1. Make a copy of the file and open the copy with `Ctrl+O`.
2. Turn on Breadcrumbs: **View > Toggle Views > Breadcrumbs**.
3. Go through the document element by element with `Ctrl+Down`, checking headings, lists and emphasis.
4. Correct anything that did not map. This is normal even for a good file.
5. Finish with [Review any import](#review-any-import).

**Check:** heading styles match the original outline, and no text, table, image or equation is missing.

**Watch out:**

- `.docx` keeps Word style names, margin styles named like `3-1`, page breaks and empty paragraphs. `.odt` keeps none of these. If an `.odt` loses blank lines or margin styles, save it as `.docx`.
- The Word **Title** style is not a heading in BrailleBlaster. It arrives as body text.
- A picture alone in its own paragraph is **dropped with its caption**. Count pictures before and after.
- Tracked changes: insertions are accepted and deletions removed. Decide this yourself before you open the file.

**What BrailleBlaster keeps from a Word file** (3.3 User Guide):

- Manual page breaks, and paragraphs with "Page break before", become braille page breaks.
- Paragraphs in the styles List, List 2 to List 9, List Continue and List Paragraph (when Word does not number them) become list items with 1-3 margins and no bullet. Line breaks inside them are kept.
- Paragraphs that Word numbers or bullets become list items with their bullets or numbers.
- A paragraph style named after a braille indent, such as "1-3" or "3-5", gets the numeric style of the same name.
- Bold, italic or all capitals that continues from one List Paragraph into the next is translated as one UEB passage.
- All other paragraphs become **Body Text** (3-1). Check the formatting and apply styles where needed.

### Repair a flat document

**When:** headings are only bold text, lists are typed bullets, and indents are spaces.

1. Read the whole source first. Work out what the author meant to be headings, lists and emphasis.
2. Fix **structure before emphasis**. Apply heading and list styles first. See [Emphasis and styles](emphasis-and-styles.md).
3. Use **Edit > Find...** with **Formatting** to find every instance of one pattern, such as every bold paragraph standing in for a heading, and fix them together. See [Find and replace text](translation-and-editing.md#find-and-replace-by-formatting).
4. Do not assume one fix fits the whole file. Fake structure is usually inconsistent.
5. Where a section has no usable structure, treat it as prose and add structure by hand.

**Check:** every fake heading and list in the source now has a real style in the Style View.

If the file is garbled beyond this, see [Convert to HTML first](#convert-to-html-first).

## Open Markdown, HTML, or plain text

**Also called:** md, html, txt, text file, web page

1. **File > Open** (`Ctrl+O`) and choose the `.md`, `.html` or `.txt` file.
2. Review the Print View, then the Braille View.
3. Correct styles that did not import as intended.
4. Finish with [Review any import](#review-any-import).

**Check:** the title, headings and paragraphs of the source are in the Print View, with sensible styles in the Style View.

**Watch out:**

- Markdown headings: `#` becomes a Centered Heading, `##` a Cell 5 Heading, and `###` to `######` all become Cell 7 Headings.
- A Markdown **line block** (lines starting with `|`) makes the import fail. Use a backslash at the end of each line for poetry.
- A Markdown **image alone in its paragraph** is dropped with its caption. Put it inside a sentence or in the same paragraph as its caption.
- Metadata is ignored. A YAML header produces no title. Build the title page yourself. See [Use the T-Page Generator](volumes-toc-tpages.md#use-the-t-page-generator).
- Plain text: every non-blank line becomes one Body Text paragraph. Hard-wrapped text becomes hundreds of short paragraphs. Unwrap it first. See [Clean a text file](source-prep.md#clean-a-text-file).
- A Markdown list is a list in structure, but you must still check its margins.

## Open LaTeX

**Also called:** tex, math paper, equations from LaTeX

1. Read the first line of the file and note the `\documentclass`. It decides the heading mapping.
2. **File > Open** (`Ctrl+O`) and choose the `.tex` file.
3. Check every equation, fraction, script and symbol against the source. LaTeX math arrives as ASCII Math.
4. Check headings. In a `report` or `book`, `\chapter` becomes a Centered Heading, `\section` a Cell 5 Heading and `\subsection` a Cell 7 Heading.
5. Finish with [Review any import](#review-any-import).

**Check:** equations show math translation in the Braille View, and headings carry the styles you expect. On screen, equations are pink in the Print View.

**Watch out:**

- `\title`, `\author`, `\date` and `\maketitle` produce **nothing**. Build the title page yourself.
- TikZ drawings are **silently dropped**. A LaTeX `figure` loses its picture and caption. Ask for a description and add a [Transcriber's Note](tables-images-notes.md#add-a-transcribers-note).
- Check exponent grouping. `x^{n+1}` and `x^n+1` are different.
- If a package or notation is not understood, [convert to HTML first](#convert-to-html-first).

## Open general XML

**When:** the file is XML but not NIMAS, for example a publisher's own format.

1. Open the file in a text editor first. Find out what each tag means: which is a heading, a paragraph, a list item, a table.
2. If BrailleBlaster does not recognize the vocabulary, convert it to HTML or another supported format with an outside tool. See [Convert to HTML first](#convert-to-html-first).
3. Open the result and finish with [Review any import](#review-any-import).

**Check:** the converted file opens, and every heading, list and table you identified in the tags is present.

**Watch out:** a `.xml` file is not NIMAS unless it is NIMAS. Opening a file with the wrong importer can run without any message and still lose structure.

## Open a NIMAS file

**Also called:** publisher file, textbook XML, NIMAC, production notes, Book Tree

1. **File > Open** (`Ctrl+O`). Choose the NIMAS XML file or the zipped package.
2. Open the **Book Tree** with **Navigate > Book Tree** (`Alt+End`). Select the arrow beside the file name to show every level of every section. Select a section and choose **Navigate** to go there. **Close** cancels.
3. Open **Tools > Production Note Manager** to deal with the publisher's production notes. For each note choose **Keep**, **Hide** or **Remove**. Or use **Keep All**, **Hide All** or **Remove All**. Select **Apply** to save or **Cancel** to leave.
4. Turn on Breadcrumbs and check headings, lists, tables and emphasis. Look for print-only formatting, such as bold headings, that mapped correctly but does not belong in braille.
5. If the file has MathML, spot-check several converted equations in the Braille View. MathML is converted to ASCII Math and translated into your chosen math code.
6. Finish with [Review any import](#review-any-import).

**Practice file:** the download page offers a sample NIMAS file for testing only. It must not be shared or distributed. For help with the NIMAC, see [the NIMAC website](https://nimac.us).

**Production notes:**

- **Hide** is the default. It leaves the note out of the braille but keeps it in the file.
- **Keep** puts the note in the braille. Use it if a note was mislabelled or is a useful picture description.
- **Remove** deletes the note from the file. It **cannot be recovered**, and APH does not recommend it.

**Check:** print and braille page information, heading levels, tables and lists came through. If an image has alt text, BrailleBlaster puts it in a new 7-5 paragraph right after the image, marked with Transcriber Note Symbols. If the image is inside a paragraph, the note goes after that paragraph. Edit or delete these notes as needed.

**Extra NIMAS markup BrailleBlaster recognizes** (publishers and transcribers can add it):

| Markup | Imported as |
| --- | --- |
| List item with class `bai-exercise` | Exercise Material style |
| List item with class `bai-index` | Index style |
| List item with class `bai-toc-entry` | TOC style |
| List item with class `bai-toc-center` | TOC Centered Heading |
| `bai-script` | Script emphasis |
| `bai-trans1` to `bai-trans5` | Transcriber-Defined Typeforms 1 to 5 |
| `bai-play` with level 0 or 1 | Prose Play 1-3 or Prose Play 5-3 |
| `bai-verse` with level 0 or 1 | Verse Play 1-5 or Verse Play 3-5 |
| `bai-stage` with level 0 or 1 | Stage Directions 7-7 or Stage Directions 9-7 |

**Watch out:** a NIMAS import saves work but does not remove proofreading. NIMAS may already number lines. If it did not, the line numbers are not formatted as such in the original file, so add them yourself. See [Add line numbers](page-control.md#add-line-numbers).

## Open an EPUB

**Also called:** ebook, epub3

1. **File > Open** (`Ctrl+O`) and choose the `.epub` file.
2. Check chapter boundaries and the order of chapters.
3. Check headings, lists, tables, images and captions, links, footnotes and math.
4. Finish with [Review any import](#review-any-import).

**Check:** chapters are in reading order, with their headings, lists and images present.

**Watch out:** chapters can arrive in the wrong order, because the order is set by the package file's spine. Read the spine and fix the source. See [Inspect a source file](source-prep.md#inspect-a-source-file).

## Open a file from an earlier BrailleBlaster

**Also called:** old file, BBX, version 1, version 2, converted file

BrailleBlaster 3.3 opens BBX and BBZ files made with BrailleBlaster 1.x and 2.0.

1. Open it as usual with `Ctrl+O`.
2. A **File converted** message tells you which version made the file and how many items were added as Body Text. Read it.
3. Find the items added as Body Text and apply the right style. Look for table of contents entries, spatial math, styles the current version lacks, tables that could not be read, and math that could not be converted.
4. Check the Braille View. The document is **translated again** with your current settings. Braille stored in the old file is not kept.
5. On first save, the Save As window opens with the name "*name* (converted).bbz". Keep that name to keep your original.

**Check:** headings, emphasis, lists, poems, tables, print page numbers, volumes, images, line numbers, boxes and page breaks came through.

**Watch out:** your original file is not changed. Converting with `brailleblaster-cli` gives the same result but does not show the File converted message.

## Open a PDF or a scan

**Also called:** scanned book, OCR, PDF import

BrailleBlaster has no PDF import. Get the text out first.

1. Triage the PDF. See [Triage a PDF](source-prep.md#triage-a-pdf).
2. Extract the text, or run OCR if it is a scan.
3. Rebuild structure, then open the result as text or Word.
4. Proofread every word against the page. Retype all math.

Best of all, ask for the original file. See [Ask for a better source](source-prep.md#ask-for-a-better-source).

**Check:** every page of the source is in the text you open, and every equation has been retyped.

**Watch out:** extracted PDF text often has the wrong reading order, and OCR makes character errors. Proofread all of it against the page.

**Related:** [Triage a PDF](source-prep.md#triage-a-pdf), [Extract text from a text PDF](source-prep.md#extract-text-from-a-text-pdf), [Run OCR on a scan](source-prep.md#run-ocr-on-a-scan)

## Review any import

Do this after every import, whatever the format.

1. Compare the Print View with the source: title, headings, lists, tables, images and captions, equations, footnotes, page numbers and special symbols.
2. Count the figures in the source and in BrailleBlaster. Read the first and last paragraph of every chapter.
3. Check the Style View or Breadcrumbs. A heading can look right but carry the wrong style.
4. Check the Braille View for margins and indents.
5. Note anything that cannot be kept, and plan a Transcriber's Note for it.

**Done when:** every item on the list has been compared with the source, and anything that cannot be kept has a note planned.

**Related:** [Open a file](open-and-import.md#open-a-file), [Choose the import path](open-and-import.md#choose-the-import-path), [Convert to HTML first](open-and-import.md#convert-to-html-first), [Convert a file with Pandoc](source-prep.md#convert-a-file-with-pandoc)

## Know what an import keeps and loses

Most formats go through the converter **Pandoc** and then through BrailleBlaster's own conversion script. What the script does not recognize, it ignores.

| In the source | In BrailleBlaster |
| --- | --- |
| Heading level 1 | Centered Heading |
| Heading level 2 | Cell 5 Heading |
| Heading levels 3 to 6 | All become Cell 7 Headings |
| Word **Title** style | Not a heading. Body Text. |
| Word **Quote** style | Displayed Blocked Text |
| A Word style named `3-1`, `1-3`, `5-7` or `7-5` (.docx only) | Those braille margins |
| **BB Empty Paragraph** style (.docx) | A blank line |
| Word page break (Ctrl+Enter) | A page break |
| Bold, italic, underline | Bold, italics, underline |
| Strikethrough | Dropped. The text stays. |
| Subscript, superscript outside math | Literal characters such as `H_2O` |
| Inline code in Markdown | Its own block, which breaks the sentence |
| Word equation | Math |
| Footnote | A superscript number and a "Footnotes" section at the end |
| Link | The link text only |
| Image alone in a paragraph | **Dropped, with its caption** |
| Image inside a sentence | Kept, with alt text |
| Document metadata, YAML header, LaTeX title | **Ignored** |
| TikZ picture | **Dropped** |

The heading, Title, Quote, strikethrough and image rows above come from the Training's reading of the importer. The 3.3 guide describes only the Word list, page-break and indent-style handling listed under [Open a Word or ODT file](#open-a-word-or-odt-file). Test them on your build.

> [!IMPORTANT]
> Dropped images, line blocks and lost metadata happen **silently**. The Braille View looks tidy. The only protection is to compare with the source after every import.

A margin style name is accepted only if both numbers are odd, both are 11 or less, and the runover is not more than two cells before the first line. `3-1`, `1-3`, `5-7`, `7-5` and `1-1` work. `2-4` and `13-1` do not.

## Convert to HTML first

**Also called:** file will not open, fallback, garbled import

**When:** a file opens badly, or the format is not supported.

1. Make the conversion in the program that made the file. For Word, use **Save As** and choose HTML. For a difficult LaTeX file, use a converter such as TeX4HT.
2. A converter such as TeX4ht writes `.xht` files. BrailleBlaster opens `.xht` directly, so do not rename them.
3. Open the HTML in BrailleBlaster with `Ctrl+O`.
4. Finish with [Review any import](#review-any-import).

HTML is the most reliable fallback because BrailleBlaster's own importers rest on the same converter. Pandoc itself works behind the scenes. You do not need to run it. It cannot read PDF.

**Check:** the HTML opens in BrailleBlaster with the headings, lists and tables the original had.

**Watch out:** check the converted file against the original. Converters can drop the same things an import does.

**Related:** [Open a file](open-and-import.md#open-a-file), [Choose the import path](open-and-import.md#choose-the-import-path), [Review any import](open-and-import.md#review-any-import), [Convert a file with Pandoc](source-prep.md#convert-a-file-with-pandoc)

Further reading in the Training course (on GitHub, outside this manual): [Lesson 2, Opening and Converting Word Documents](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/02-opening-word-documents.md), [Lesson 14, Importing Source Formats I: Markdown and OpenDocument](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/14-importing-markdown-and-opendocument.md), [Lesson 15, Importing Source Formats II: LaTeX, XML, NIMAS, and EPUB](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/15-importing-latex-xml-nimas-epub.md), [Lesson 16, Choosing an Import Workflow](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/16-choosing-an-import-workflow.md), [Lesson 17, What Pandoc Does for BrailleBlaster](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/17-what-pandoc-does.md), [Lesson 20, Importing and Working with NIMAS Files](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/20-nimas-production-files.md), and [Lesson 33, What Makes a Good Source](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/33-what-makes-a-good-source.md).

Report a problem with this page: [open a GitHub issue form for this page](https://github.com/mrhunsaker/BrailleBlaster_Manual/issues/new?title=Problem%20on%20page%3A%20Open%20and%20import%20a%20source%20file&body=Page%3A%20open-and-import.md%0ATask%20or%20section%3A%0ABrailleBlaster%20version%20%28Help%20%3E%20About%29%3A%0AWhat%20I%20expected%3A%0AWhat%20happened%3A%0A%0ADo%20not%20include%20student%20information.). It opens outside this manual. Do not put student information in it.
