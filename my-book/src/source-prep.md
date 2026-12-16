# Prepare and inspect a source file

Work done on the source before it is opened saves far more time than repair afterward. These tasks use tools outside BrailleBlaster: Word, LibreOffice, Google Docs, and a few free command-line programs. They are written as short procedures. BrailleBlaster itself has not been used to confirm the file-handling results below, so test on your own copy.

**Tasks in this chapter**

- [Rank a source](#rank-a-source)
- [Prepare a Word file](#prepare-a-word-file)
- [Prepare a LibreOffice, OpenOffice, or Google Docs file](#prepare-a-libreoffice-openoffice-or-google-docs-file)
- [Prepare a Markdown file](#prepare-a-markdown-file)
- [Check a LaTeX file](#check-a-latex-file)
- [Clean a text file](#clean-a-text-file)
- [Triage a PDF](#triage-a-pdf)
- [Extract text from a text PDF](#extract-text-from-a-text-pdf)
- [Run OCR on a scan](#run-ocr-on-a-scan)
- [Inspect a source file](#inspect-a-source-file)
- [Convert a file with Pandoc](#convert-a-file-with-pandoc)
- [Ask for a better source](#ask-for-a-better-source)

## Rank a source

From best to worst. Each step down means more work and more risk.

| Rank | Source | What to expect |
| --- | --- | --- |
| 1 | NIMAS file set from a publisher | Best case. Still proofread. |
| 2 | Word or LibreOffice file with real styles | Very good. |
| 3 | EPUB built with structure | Good. Check the chapter order. |
| 4 | Markdown, LaTeX or HTML written with structure | Excellent for math (LaTeX) and plain structure (Markdown). |
| 5 | Flat Word file that only looks formatted | Most structure must be rebuilt. |
| 6 | Plain text | No structure, but no damage. |
| 7 | Text-based PDF | Reading order may be wrong. |
| 8 | Scanned PDF or photograph | Must be OCR'd. Every word must be proofread. |
| 9 | Print only | Scan, OCR and proofread, or retype. |

**Steps:**

1. Identify the format, and open the file in its own program as well as in BrailleBlaster.
2. Place it on the ladder. Decide whether to repair it, rebuild it, or ask for a better one.
3. Look for the losses listed in [Know what an import keeps and loses](open-and-import.md#know-what-an-import-keeps-and-loses).
4. Make a copy and work on the copy.
5. Record the decision on an Import Log. See [Job aids](job-management.md#keep-records).

**Done when:** the source has a rank, and you have decided to repair it, rebuild it, or ask for a better one.

## Prepare a Word file

**Also called:** fix a Word document before importing, clean up the source

1. Save a copy with a new name.
2. Accept or reject tracked changes yourself.
3. **Apply real styles.** Select each fake heading and apply a Heading style. Select each list and apply a list style, then delete typed bullets.
4. **Remove layout tricks.** Delete runs of spaces, tabs used to indent, and empty paragraphs used as spacing.
5. Set every picture to **In Line with Text**, in a paragraph that has text. Add alt text: open the picture's context menu with `Shift+F10` and choose **View Alt Text**.
6. Type equations with `Alt+=`, not as pictures.
7. Replace each text box with an ordinary paragraph placed in reading order.
8. Run **Check Accessibility** and fix what it finds.
9. Save as `.docx`. Do not use the old `.doc` format.

**Word keys that help:**

| Action | Windows keys |
| --- | --- |
| Heading 1, 2, 3 | `Ctrl+Alt+1`, `Ctrl+Alt+2`, `Ctrl+Alt+3` |
| Normal | `Ctrl+Shift+N` |
| Apply Styles box (type a style name) | `Ctrl+Shift+S` |
| Styles pane | `Alt+Ctrl+Shift+S` |
| Page break | `Ctrl+Enter` |
| Insert an equation | `Alt+=` |
| Footnote | `Ctrl+Alt+F` |
| Show formatting marks | `Ctrl+Shift+8` |
| Reveal Formatting | `Shift+F1` |

**Blank line and page break:** use a paragraph in the style **BB Empty Paragraph** for a blank line. A truly empty paragraph also works. Use `Ctrl+Enter` for a page break, never a style.

**Set braille margins from Word:** create a paragraph style named exactly `3-1` (or `1-3`, `5-7`, `7-5`). Apply it to the paragraph. See the [naming rule](open-and-import.md#know-what-an-import-keeps-and-loses). This works only from `.docx`.

**Watch out:** a picture alone in its own paragraph is dropped on import, with its caption. Keep every picture in line with text.

**Related:** [Prepare a LibreOffice, OpenOffice, or Google Docs file](source-prep.md#prepare-a-libreoffice-openoffice-or-google-docs-file), [Clean a text file](source-prep.md#clean-a-text-file), [Inspect a source file](source-prep.md#inspect-a-source-file), [Ask for a better source](source-prep.md#ask-for-a-better-source)

## Prepare a LibreOffice, OpenOffice, or Google Docs file

The principle is the same everywhere: apply a style, never fake one.

1. Apply real heading and list styles, and delete typed bullets and layout spaces.
2. Put pictures in line with text and add alt text.
3. Save as `.docx`. Use `.odt` only if you need nothing but the basics.
4. Open the result in BrailleBlaster and compare the headings with the original outline.

- **LibreOffice Writer.** Headings: `Ctrl+1`, `Ctrl+2`, `Ctrl+3`. Lists: Apply a list paragraph style. Check structure: Navigator `F5`, Styles sidebar `F11`.
- **Google Docs.** Headings: `Ctrl+Alt+1` to `Ctrl+Alt+6`. Lists: Bulleted `Ctrl+Shift+8`, numbered `Ctrl+Shift+7`. Check structure: Document outline.

**Export from Google Docs:** **File > Download**, then choose Microsoft Word (.docx).

**Check:** the `.docx` opens in BrailleBlaster with headings that match your outline of the original.

**Watch out:** `.odt` files are read without style names, page breaks or empty paragraphs. A margin style such as `3-1` has no effect in an `.odt`. Save as `.docx`.

**Related:** [Prepare a Word file](source-prep.md#prepare-a-word-file), [Clean a text file](source-prep.md#clean-a-text-file), [Inspect a source file](source-prep.md#inspect-a-source-file), [Ask for a better source](source-prep.md#ask-for-a-better-source)

## Prepare a Markdown file

- **Poetry or any line-by-line text:** End each line with a backslash. Never use line blocks (lines that start with a vertical bar).
- **An image:** Put it inside a sentence, or in the same paragraph as its caption text.
- **Title and author:** Do not rely on a YAML header. Build the title page yourself.
- **Strikethrough `~~x~~`:** Lost. Mark it another way, with a note.
- **`H~2~O`, `x^2^`:** Become literal text outside math. Use a math expression.
- **Inline `code`:** Breaks the sentence into blocks. Avoid it in running text.
- **Footnote:** Becomes a superscript number and a Footnotes section. Decide whether to move notes.
- **Link:** Only the text is kept. Spell out any address the reader needs.
- **Pipe table:** Becomes a simple table. Check the table type.

## Check a LaTeX file

1. Read the first line and note the `\documentclass`.
2. Search for `\maketitle`, `\includegraphics`, `tikzpicture` and `figure`. Plan for each. All of them are lost or altered.
3. Search for `\newcommand` and `\def`. Simple macros expand, but complicated ones may not.
4. Scan the packages. One that changes how text is typeset is harmless. One that creates content, such as TikZ, is lost.
5. Open it and check every equation against the source.

**Reading an equation:** ask what the outermost operation is, what its parts are in order, and whether any part is itself a structure. For `\frac{-b \pm \sqrt{b^2-4ac}}{2a}`, the outermost is a fraction, the top is a root, and the bottom is `2a`.

**Done when:** you have a list of everything in the file that will be lost or changed, and a plan for each.

**Watch out:** TikZ pictures, `\maketitle` and `\title` produce nothing when imported.

## Clean a text file

**Also called:** unwrap lines, hard returns, encoding, UTF-8, strange characters

1. List the unusual characters:

   ```bash
   grep -nP '[^\x00-\x7F]' file.txt
   ```

2. For each one decide to keep it (real math symbols, a degree sign), replace it (ligatures, curly quotes if your rules need it), or delete it (soft hyphens, zero-width spaces, a byte-order mark).
3. Unwrap hard-wrapped text so each paragraph is one line. Hyphenated words stay hyphenated, so search the result for `- ` and fix by hand.
4. Check the encoding. If accented letters look wrong, try `iconv -f WINDOWS-1252 -t UTF-8 file.txt > utf8.txt`.
5. Search for typed bullets and numbers that should be list structure.
6. Save as UTF-8 with a `.txt` extension and open it.

**Check:** the file is UTF-8, each paragraph is on one line, and a search for unusual characters finds only ones you meant to keep.

**Watch out:** characters not allowed in XML 1.0 are deleted from a text file on import, with only a log entry to show for it. Clean control characters first.

**Related:** [Prepare a Word file](source-prep.md#prepare-a-word-file), [Prepare a LibreOffice, OpenOffice, or Google Docs file](source-prep.md#prepare-a-libreoffice-openoffice-or-google-docs-file), [Inspect a source file](source-prep.md#inspect-a-source-file), [Ask for a better source](source-prep.md#ask-for-a-better-source)

## Triage a PDF

**Also called:** scan, OCR, text layer, is it a scan

A PDF is a picture of a page that happens to hold some text. It has no headings, lists or reading order. Always ask for the original.

1. Run `pdfinfo file.pdf` and note the page count and whether it says **Tagged**.
2. Run `pdffonts file.pdf`. If fonts are listed, there is a text layer. If none are listed, it is a scan.
3. Open the PDF and try to select some words.
4. Decide: tagged or clean text, extract it. A scan, OCR it. Damaged or math-heavy, ask for the original.
5. Record the decision on the Import Log.

**Done when:** you have decided to extract, to OCR, or to ask for the original, and you have recorded it.

**Related:** [Extract text from a text PDF](source-prep.md#extract-text-from-a-text-pdf), [Run OCR on a scan](source-prep.md#run-ocr-on-a-scan), [Open a PDF or a scan](open-and-import.md#open-a-pdf-or-a-scan)

## Extract text from a text PDF

1. Run `pdftotext file.pdf out.txt`. Use the default mode, **not** `-layout`. The layout mode puts columns side by side, which is useless for braille.
2. Delete running heads and page numbers that fell inside paragraphs. Keep page numbers in your notes if the braille needs them.
3. Unwrap hard-wrapped lines and clean invisible characters. See [Clean a text file](#clean-a-text-file).
4. Rebuild headings, lists and tables.
5. Compare with the PDF page by page.

**Check:** the text matches the PDF page by page, with columns in reading order and no page numbers inside paragraphs.

**Watch out:** do not use the `-layout` option. It puts columns side by side, which is useless for braille.

**Related:** [Triage a PDF](source-prep.md#triage-a-pdf), [Run OCR on a scan](source-prep.md#run-ocr-on-a-scan), [Open a PDF or a scan](open-and-import.md#open-a-pdf-or-a-scan)

## Run OCR on a scan

1. Turn each page into an image at 300 dpi: `pdftoppm -r 300 -png scan.pdf page`
2. Recognize the text: `tesseract page-1.png out -l eng`
3. For a whole PDF at once: `ocrmypdf --deskew --rotate-pages --sidecar text.txt scan.pdf scan-ocr.pdf`
4. Proofread every word against the page.

Common OCR mistakes to look for:

| On the page | OCR may read |
| --- | --- |
| `m` | `rn` |
| `w` | `vv` |
| `1` (one) | `l` or `I` |
| `0` (zero) | `O` |
| `e` | `c` |
| An apostrophe or comma | Missing |
| A letter with an accent | A plain letter |

**Math:** never trust extracted math. Look at the page and retype each equation in the ASCII Math Hub. See [Build an equation in the ASCII Math Hub](math.md#build-an-equation-in-the-ascii-math-hub).

**Check:** every page's text has been proofread against its page image.

**Watch out:** OCR output looks tidy but is often wrong at the character level, and it cannot be trusted for math.

**Related:** [Triage a PDF](source-prep.md#triage-a-pdf), [Extract text from a text PDF](source-prep.md#extract-text-from-a-text-pdf), [Open a PDF or a scan](open-and-import.md#open-a-pdf-or-a-scan)

## Inspect a source file

DOCX, ODT, EPUB, NIMAS and BBZ files are zip archives. Work on a copy.

**List the parts:** `unzip -l file.docx`

**Word: are there real styles?**

```bash
unzip -p file.docx word/document.xml | grep -o 'w:pStyle w:val="[^"]*"' | sort | uniq -c
```

Real headings give counts such as `Heading1`. **Nothing printed means the structure is fake.**

**Word: floating pictures, text boxes, tracked changes, equations, page breaks**

```bash
unzip -p file.docx word/document.xml | grep -o '<wp:anchor' | wc -l        # floating pictures
unzip -p file.docx word/document.xml | grep -o 'w:txbxContent' | wc -l     # text boxes
unzip -p file.docx word/document.xml | grep -o '<w:ins ' | wc -l          # tracked insertions
unzip -p file.docx word/document.xml | grep -o '<m:oMath>' | wc -l        # equations
unzip -p file.docx word/document.xml | grep -o 'w:br w:type="page"' | wc -l   # page breaks
```

**Word: style names in use:** `unzip -p file.docx word/styles.xml | grep -o 'w:name w:val="[^"]*"'`

**EPUB: reading order**

1. Open `META-INF/container.xml` to find the package file.
2. In the package file, read the `<spine>` for the order of chapters.
3. Open each chapter's XHTML in a browser.

**Done when:** you know whether the file has real styles, and how many floating pictures, text boxes, tracked changes and equations it holds.

**Related:** [Prepare a Word file](source-prep.md#prepare-a-word-file), [Prepare a LibreOffice, OpenOffice, or Google Docs file](source-prep.md#prepare-a-libreoffice-openoffice-or-google-docs-file), [Clean a text file](source-prep.md#clean-a-text-file), [Ask for a better source](source-prep.md#ask-for-a-better-source)

## Convert a file with Pandoc

**When:** a file does not open cleanly in BrailleBlaster, and you want to convert it to HTML and open that instead. BrailleBlaster has its own copy of Pandoc, so you only need this to make a fallback copy. Try opening the original first.

1. Check whether Pandoc is installed: `pandoc --version`. If it is not, install it. On Windows, use the installer from [the Pandoc installation page](https://pandoc.org/installing.html) and open a new terminal afterward. On macOS, use `brew install pandoc`. On Debian or Ubuntu, use `sudo apt install pandoc`.
2. In a terminal, go to the folder that holds the file.
3. Run the command for your file:

   ```bash
   pandoc input.md -o output.html
   pandoc input.tex -s -o output.html
   pandoc input.epub -o output.html
   pandoc input.txt -f markdown -t html -o output.html
   ```

4. Open the HTML in BrailleBlaster with `Ctrl+O`.
5. Treat it as a new import. See [Review any import](open-and-import.md#review-any-import).

**Check:** the HTML opens in BrailleBlaster with the headings, lists and equations the original had.

**Watch out:**

- Pandoc converts document structure only. It does not apply braille rules, and you always finish in BrailleBlaster.
- A warning that math could not be converted means the expression may stay as raw TeX. Rebuild it in the [ASCII Math Hub](math.md#build-an-equation-in-the-ascii-math-hub).
- Garbled characters mean an encoding problem. Re-save the source as UTF-8 and convert again.
- Keep the original file untouched, and run Pandoc on a copy.

**Related:** [Open a file](open-and-import.md#open-a-file), [Choose the import path](open-and-import.md#choose-the-import-path), [Review any import](open-and-import.md#review-any-import), [Convert to HTML first](open-and-import.md#convert-to-html-first)

## Ask for a better source

Keep it short and specific. A model message:

> Thank you for sending the chapter. To make an accurate braille copy, could you send the original Word file instead of a PDF? If it was written in Word, it would help if headings use Word's Heading styles and lists use list styles, pictures sit inside a line of text with alt text, and equations were typed with Word's equation tool and not pasted as pictures. If the publisher supplied a NIMAS file for this title, that would be even better.

**What good source looks like:**

- Real styles for headings, lists, quotations, captions and notes.
- No text boxes, columns or layout tables.
- Images in line with their text, with alt text.
- Math as equations, not pictures.
- Tables as real tables with a header row.
- Print page numbers marked in the text if the braille must refer to them.
- A NIMAS file set for a textbook, when the student qualifies.

**Related:** [Prepare a Word file](source-prep.md#prepare-a-word-file), [Prepare a LibreOffice, OpenOffice, or Google Docs file](source-prep.md#prepare-a-libreoffice-openoffice-or-google-docs-file), [Clean a text file](source-prep.md#clean-a-text-file), [Inspect a source file](source-prep.md#inspect-a-source-file)

Further reading in the Training course (on GitHub, outside this manual): [Lesson 33, What Makes a Good Source](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/33-what-makes-a-good-source.md), [Lesson 34, Markdown Syntax Guide for Braille Sources](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/34-markdown-syntax-guide.md), [Lesson 35, Word: Building Structure with Styles](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/35-word-structure-with-styles.md), [Lesson 36, LibreOffice, OpenOffice, and Google Docs](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/36-libreoffice-openoffice-and-google-docs.md), [Lesson 39, Inside the Packages: DOCX, ODT, EPUB, eBraille, NIMAS, and BBX](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/39-inside-the-packages.md), [Lesson 40, LaTeX for Transcribers](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/40-latex-for-transcribers.md), [Lesson 41, Text Encoding, Clean Text, and Braille Characters](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/41-text-encoding-and-braille-characters.md), and [Lesson 42, PDFs, Scans, and OCR](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/42-pdfs-scans-and-ocr.md).

Report a problem with this page: [open a GitHub issue form for this page](https://github.com/mrhunsaker/BrailleBlaster_Manual/issues/new?title=Problem%20on%20page%3A%20Prepare%20and%20inspect%20a%20source%20file&body=Page%3A%20source-prep.md%0ATask%20or%20section%3A%0ABrailleBlaster%20version%20%28Help%20%3E%20About%29%3A%0AWhat%20I%20expected%3A%0AWhat%20happened%3A%0A%0ADo%20not%20include%20student%20information.). It opens outside this manual. Do not put student information in it.
