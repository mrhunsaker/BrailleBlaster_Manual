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
- [Open a PDF or a scan](#open-a-pdf-or-a-scan)
- [Review any import](#review-any-import)
- [Know what an import keeps and loses](#know-what-an-import-keeps-and-loses)
- [Convert to HTML first](#convert-to-html-first)

## Open a file

1. Go to **File > Open** (`Ctrl+O`).
2. Choose the file and activate **Open**.
3. Look at the Print View, the Style View and the Breadcrumbs before you edit anything.

**Accepted types:** BBX, BBZ, BRF (preview only), BRL, Word `.docx`, EPUB, HTML and XHTML, Markdown, OpenDocument `.odt`, LaTeX `.tex`, plain text, and NIMAS XML or ZIP.

**Watch out:** the extension is not the whole story. A `.docx` made in Word, in Google Docs and by a LaTeX tool can import differently. A `.xml` file is not automatically NIMAS.

## Choose the import path

| Your source is | Do this |
| --- | --- |
| A NIMAS file or zip | [Open a NIMAS file](#open-a-nimas-file). This is the richest source. |
| A Word file built with real styles | [Open a Word or ODT file](#open-a-word-or-odt-file). Save as `.docx`, not `.odt`, if you have a choice. |
| A Word file that only looks formatted | Ask for a better file, or rebuild the structure after opening. See [Repair a flat document](#repair-a-flat-document). |
| Markdown, HTML or LaTeX | [Open Markdown, HTML, or plain text](#open-markdown-html-or-plain-text) or [Open LaTeX](#open-latex). |
| An EPUB | [Open an EPUB](#open-an-epub). |
| General XML, not NIMAS | [Open general XML](#open-general-xml). |
| A PDF or a scan | [Open a PDF or a scan](#open-a-pdf-or-a-scan). BrailleBlaster cannot read PDFs. |
| Plain text | [Open Markdown, HTML, or plain text](#open-markdown-html-or-plain-text). Unwrap hard-wrapped lines first. |
| Something unusual or unsupported | [Convert to HTML first](#convert-to-html-first). |

For the full set of questions, see the [import decision tree](decision-guides.md#which-import-path).

## Open a Word or ODT file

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

### Repair a flat document

**When:** headings are only bold text, lists are typed bullets, and indents are spaces.

1. Read the whole source first. Work out what the author meant to be headings, lists and emphasis.
2. Fix **structure before emphasis**. Apply heading and list styles first. See [Emphasis and styles](emphasis-and-styles.md).
3. Use **Edit > Find and Replace** with **Formatting** to find every instance of one pattern, such as every bold paragraph standing in for a heading, and fix them together. See [Find and replace text](translation-and-editing.md#find-and-replace-by-formatting).
4. Do not assume one fix fits the whole file. Fake structure is usually inconsistent.
5. Where a section has no usable structure, treat it as prose and add structure by hand.

If the file is garbled beyond this, see [Convert to HTML first](#convert-to-html-first).

## Open Markdown, HTML, or plain text

1. **File > Open** (`Ctrl+O`) and choose the `.md`, `.html` or `.txt` file.
2. Review the Print View, then the Braille View.
3. Correct styles that did not import as intended.
4. Finish with [Review any import](#review-any-import).

**Watch out:**

- Markdown headings: `#` becomes a Centered Heading, `##` a Cell 5 Heading, and `###` to `######` all become Cell 7 Headings.
- A Markdown **line block** (lines starting with `|`) makes the import fail. Use a backslash at the end of each line for poetry.
- A Markdown **image alone in its paragraph** is dropped with its caption. Put it inside a sentence or in the same paragraph as its caption.
- Metadata is ignored. A YAML header produces no title. Build the title page yourself. See [T-pages](volumes-toc-tpages.md#use-the-t-page-generator).
- Plain text: every non-blank line becomes one Body Text paragraph. Hard-wrapped text becomes hundreds of short paragraphs. Unwrap it first. See [Clean a text file](source-prep.md#clean-a-text-file).
- A Markdown list is a list in structure, but you must still check its margins.

## Open LaTeX

1. Read the first line of the file and note the `\documentclass`. It decides the heading mapping.
2. **File > Open** (`Ctrl+O`) and choose the `.tex` file.
3. Check every equation, fraction, script and symbol against the source. LaTeX math arrives as ASCII Math.
4. Check headings. In a `report` or `book`, `\chapter` becomes a Centered Heading, `\section` a Cell 5 Heading and `\subsection` a Cell 7 Heading.
5. Finish with [Review any import](#review-any-import).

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

## Open a NIMAS file

1. **File > Open** (`Ctrl+O`). Choose the NIMAS XML file or the zipped package.
2. Press `Alt+End` to open the **Book Tree**. Use it to get an overview and to jump by section and heading.
3. Read the **Publisher's Production Notes**. Use the Production Note Manager to keep, hide or remove each note. Ask of each: does it help produce the braille, or is it irrelevant to the reader?
4. Turn on Breadcrumbs and check headings, lists, tables and emphasis. Look for print-only formatting, such as bold headings, that mapped correctly but does not belong in braille.
5. If the file has MathML, spot-check several converted equations in the Braille View.
6. For a large book shared among transcribers, use the file-dividing tools to split along the publisher's sections.
7. Finish with [Review any import](#review-any-import).

**Check:** print and braille page information, heading levels, tables and lists came through, and image alt text appears as Transcriber's Notes with 7-5 margins.

**Watch out:** a NIMAS import saves work but does not remove proofreading. NIMAS may already number lines. If it did not, add them yourself. See [Add line numbers](page-control.md#add-line-numbers).

## Open an EPUB

1. **File > Open** (`Ctrl+O`) and choose the `.epub` file.
2. Check chapter boundaries and the order of chapters.
3. Check headings, lists, tables, images and captions, links, footnotes and math.
4. Finish with [Review any import](#review-any-import).

**Watch out:** chapters can arrive in the wrong order, because the order is set by the package file's spine. Read the spine and fix the source. See [Inspect a source file](source-prep.md#inspect-a-source-file).

## Open a PDF or a scan

BrailleBlaster has no PDF import. Get the text out first.

1. Triage the PDF. See [Triage a PDF](source-prep.md#triage-a-pdf).
2. Extract the text, or run OCR if it is a scan.
3. Rebuild structure, then open the result as text or Word.
4. Proofread every word against the page. Retype all math.

Best of all, ask for the original file. See [Ask for a better source](source-prep.md#ask-for-a-better-source).

## Review any import

Do this after every import, whatever the format.

1. Compare the Print View with the source: title, headings, lists, tables, images and captions, equations, footnotes, page numbers and special symbols.
2. Count the figures in the source and in BrailleBlaster. Read the first and last paragraph of every chapter.
3. Check the Style View or Breadcrumbs. A heading can look right but carry the wrong style.
4. Check the Braille View for margins and indents.
5. Note anything that cannot be kept, and plan a Transcriber's Note for it.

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

> [!IMPORTANT]
> Dropped images, line blocks and lost metadata happen **silently**. The Braille View looks tidy. The only protection is to compare with the source after every import.

A margin style name is accepted only if both numbers are odd, both are 11 or less, and the runover is not more than two cells before the first line. `3-1`, `1-3`, `5-7`, `7-5` and `1-1` work. `2-4` and `13-1` do not.

## Convert to HTML first

**When:** a file opens badly, or the format is not supported.

1. Make the conversion in the program that made the file. For Word, use **Save As** and choose HTML. For a difficult LaTeX file, use a converter such as TeX4HT.
2. If the converter writes `.xht`, rename it to `.xhtml`.
3. Open the HTML in BrailleBlaster with `Ctrl+O`.
4. Finish with [Review any import](#review-any-import).

HTML is the most reliable fallback because BrailleBlaster's own importers rest on the same converter. Pandoc itself works behind the scenes. You do not need to run it. It cannot read PDF.

Further reading: Training [Lesson 2](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/02-opening-word-documents.md), [14](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/14-importing-markdown-and-opendocument.md), [15](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/15-importing-latex-xml-nimas-epub.md), [16](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/16-choosing-an-import-workflow.md), [17](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/17-what-pandoc-does.md), [20](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/20-nimas-production-files.md), [33](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/33-what-makes-a-good-source.md).
