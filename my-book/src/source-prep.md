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

## Prepare a Word file

1. Save a copy with a new name.
2. Accept or reject tracked changes yourself.
3. **Apply real styles.** Select each fake heading and apply a Heading style. Select each list and apply a list style, then delete typed bullets.
4. **Remove layout tricks.** Delete runs of spaces, tabs used to indent, and empty paragraphs used as spacing.
5. Set every picture to **In Line with Text**, in a paragraph that has text. Add alt text: right-click the picture and choose **View Alt Text**.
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

## Prepare a LibreOffice, OpenOffice, or Google Docs file

The principle is the same everywhere: apply a style, never fake one.

1. Apply real heading and list styles, and delete typed bullets and layout spaces.
2. Put pictures in line with text and add alt text.
3. Save as `.docx`. Use `.odt` only if you need nothing but the basics.
4. Open the result in BrailleBlaster and compare the headings with the original outline.

| Program | Headings | Lists | Check structure |
| --- | --- | --- | --- |
| LibreOffice Writer | `Ctrl+1`, `Ctrl+2`, `Ctrl+3` | Apply a list paragraph style | Navigator `F5`, Styles sidebar `F11` |
| Google Docs | `Ctrl+Alt+1` to `Ctrl+Alt+6` | Bulleted `Ctrl+Shift+8`, numbered `Ctrl+Shift+7` | Document outline |

**Export from Google Docs:** **File > Download**, then choose Microsoft Word (.docx).

**Watch out:** `.odt` files are read without style names, page breaks or empty paragraphs. A margin style such as `3-1` has no effect in an `.odt`. Save as `.docx`.

## Prepare a Markdown file

| In Markdown | Do this |
| --- | --- |
| Poetry or any line-by-line text | End each line with a backslash. Never use line blocks (lines that start with a vertical bar). |
| An image | Put it inside a sentence, or in the same paragraph as its caption text. |
| Title and author | Do not rely on a YAML header. Build the title page yourself. |
| Strikethrough `~~x~~` | Lost. Mark it another way, with a note. |
| `H~2~O`, `x^2^` | Become literal text outside math. Use a math expression. |
| Inline `code` | Breaks the sentence into blocks. Avoid it in running text. |
| Footnote | Becomes a superscript number and a Footnotes section. Decide whether to move notes. |
| Link | Only the text is kept. Spell out any address the reader needs. |
| Pipe table | Becomes a simple table. Check the table type. |

## Check a LaTeX file

1. Read the first line and note the `\documentclass`.
2. Search for `\maketitle`, `\includegraphics`, `tikzpicture` and `figure`. Plan for each. All of them are lost or altered.
3. Search for `\newcommand` and `\def`. Simple macros expand, but complicated ones may not.
4. Scan the packages. One that changes how text is typeset is harmless. One that creates content, such as TikZ, is lost.
5. Open it and check every equation against the source.

**Reading an equation:** ask what the outermost operation is, what its parts are in order, and whether any part is itself a structure. For `\frac{-b \pm \sqrt{b^2-4ac}}{2a}`, the outermost is a fraction, the top is a root, and the bottom is `2a`.

## Clean a text file

1. List the unusual characters:

   ```bash
   grep -nP '[^\x00-\x7F]' file.txt
   ```

2. For each one decide to keep it (real math symbols, a degree sign), replace it (ligatures, curly quotes if your rules need it), or delete it (soft hyphens, zero-width spaces, a byte-order mark).
3. Unwrap hard-wrapped text so each paragraph is one line. Hyphenated words stay hyphenated, so search the result for `- ` and fix by hand.
4. Check the encoding. If accented letters look wrong, try `iconv -f WINDOWS-1252 -t UTF-8 file.txt > utf8.txt`.
5. Search for typed bullets and numbers that should be list structure.
6. Save as UTF-8 with a `.txt` extension and open it.

**Watch out:** characters not allowed in XML 1.0 are deleted from a text file on import, with only a log entry to show for it. Clean control characters first.

## Triage a PDF

A PDF is a picture of a page that happens to hold some text. It has no headings, lists or reading order. Always ask for the original.

1. Run `pdfinfo file.pdf` and note the page count and whether it says **Tagged**.
2. Run `pdffonts file.pdf`. If fonts are listed, there is a text layer. If none are listed, it is a scan.
3. Open the PDF and try to select some words.
4. Decide: tagged or clean text, extract it. A scan, OCR it. Damaged or math-heavy, ask for the original.
5. Record the decision on the Import Log.

## Extract text from a text PDF

1. Run `pdftotext file.pdf out.txt`. Use the default mode, **not** `-layout`. The layout mode puts columns side by side, which is useless for braille.
2. Delete running heads and page numbers that fell inside paragraphs. Keep page numbers in your notes if the braille needs them.
3. Unwrap hard-wrapped lines and clean invisible characters. See [Clean a text file](#clean-a-text-file).
4. Rebuild headings, lists and tables.
5. Compare with the PDF page by page.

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

**Math:** never trust extracted math. Look at the page and retype each equation in the ASCII Math Hub. See [Math](math.md#build-an-equation-in-the-ascii-math-hub).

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

Further reading: Training [Lesson 33](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/33-what-makes-a-good-source.md), [34](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/34-markdown-syntax-guide.md), [35](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/35-word-structure-with-styles.md), [36](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/36-libreoffice-openoffice-and-google-docs.md), [39](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/39-inside-the-packages.md), [40](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/40-latex-for-transcribers.md), [41](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/41-text-encoding-and-braille-characters.md), [42](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/42-pdfs-scans-and-ocr.md).
