# Decision guides

Each guide is a numbered list of questions. Answer the first, follow the instruction to the next, and stop at the action. A guide summarises decisions made elsewhere in this manual. It does not replace the standards or your agency's style sheet. When none fits, decide on judgment and write the decision down.

- [Which translation control](#which-translation-control)
- [Which table type](#which-table-type)
- [Which import path](#which-import-path)
- [Describe, make a graphic, or omit](#describe-make-a-graphic-or-omit)
- [Do I flag this as math](#do-i-flag-this-as-math)
- [Keep or ignore this emphasis](#keep-or-ignore-this-emphasis)
- [List, box, or plain text](#list-box-or-plain-text)
- [Should this be a transcriber's note](#should-this-be-a-transcribers-note)
- [Which deliverable](#which-deliverable)

## Which translation control

1. Is it about what this learner has been taught, for the **whole document**? Yes: [Contraction Relaxer](translation-and-editing.md#relax-contractions-for-a-learner), with an uncontracted standard selected. No: go to 2.
2. Is it about which **code or grade** the whole document uses? Yes: [Braille Standard](translation-and-editing.md#choose-the-braille-standard). For fully contracted choose **UEB**. No: go to 3.
3. Is the text **math**? Yes: [Flag text as math](math.md#flag-text-as-math). No: go to 4.
4. Must the passage be **exact**, such as code? Yes: go to 5. No: go to 6.
5. Do you need the **literal ASCII** translation? Yes: **Direct** (`Ctrl+D`). No: **Uncontracted** (`Ctrl+Shift+T`).
6. Is a **word or character** translating wrongly? Yes: [Correct Braille Translation](translation-and-editing.md#correct-a-translation) (`Ctrl+T`), saved locally unless sure. No: go to 7.
7. Need to **type braille directly**? Yes: [Six Key Mode](translation-and-editing.md#type-braille-directly) (`Alt+X`). No: leave the translation alone.

## Which table type

1. Is it really **tabular data** a reader compares? No: it is probably a list. Yes: go to 2.
2. Build it as **Simple**. Is **Total Width** no wider than the cells per line? Yes: use Simple. No: go to 3.
3. Can one cell between columns or custom widths make it fit? Yes: do that and check. No: go to 4.
4. Is each row a labelled thing with several attributes? Yes: **Listed**. No: go to 5.
5. Do the columns form levels? Yes: **Stairstep**. No: **Linear**.
6. Always check the Braille View, and write the note for any change of format.

## Which import path

1. What is the source? NIMAS file or zip: [NIMAS importer](open-and-import.md#open-a-nimas-file). Word: go to 2. Markdown, LaTeX or HTML: go to 4. PDF or scan: go to 6. Plain text: go to 7.
2. Does `w:pStyle` appear in the file? (See [Inspect a source file](source-prep.md#inspect-a-source-file).) No: structure is fake. Ask for a better file or rebuild. Yes: go to 3.
3. Check for floating pictures, text boxes and Title-style headings, then import.
4. Does it contain a Markdown line block, a stand-alone image, or a LaTeX figure or TikZ picture? Yes: fix those first. No: go to 5.
5. Open it, and check the title, headings and every equation.
6. Run `pdfinfo` and `pdffonts`. Text layer: extract with `pdftotext`. No text layer: OCR it. Always proofread against the page and retype math. Better: ask for the original.
7. One paragraph per line? Yes: open it. No: unwrap and clean first.

## Describe, make a graphic, or omit

1. Is the image decoration? Yes: **omit**, with a note if your agency requires one. No: go to 2.
2. Can its key information be said in words? Yes: go to 3. No: go to 4.
3. Does it merely illustrate what the text says? Yes: **short description**. No: **full description** with values and labels.
4. Does the reader need to know where things are or how they connect? Yes: **tactile graphic plus description**. No: full description.
5. Will the student produce or analyse a similar figure? Yes: a tactile graphic is likely required. Plan the page.

## Do I flag this as math

See [Decide whether text is math](math.md#decide-whether-text-is-math).

## Keep or ignore this emphasis

1. Does it carry meaning (defined term, title mentioned in text, foreign word, stressed word)? Yes: **keep it**. No: go to 2.
2. Is it decoration, or a heading's own bold, or a whole spelling list, or a complete-heading title? Yes: **ignore it**. No: go to 3.
3. Is it on a letter standing alone, a prefix or suffix standing alone, or a part-of-speech abbreviation? Yes: **ignore it, and note the change** on the Transcriber's Notes page. No: go to 4.
4. Is it on an alphabetic reference entry word, a play's stage direction, an exercise number, or text already in quotation marks? Yes: **ignore it** unless it is needed for distinction. No: go to 5.
5. Is it highlighting or colour the teacher refers to? Yes: a **transcriber-defined typeform**, listed on the Special Symbols page. No: decide, record it, and follow your style sheet.

The full rules, with their sections in *Braille Formats 2016*, are in [Decide whether to keep print emphasis](emphasis-and-styles.md#decide-whether-to-keep-print-emphasis).

## List, box, or plain text

1. Is it a real enumeration of separate, parallel items? No: it may be one sentence broken across lines. Join it. Yes: a [list style](emphasis-and-styles.md#apply-list-styles).
2. Is the text set off in print **and** does the reader need to know? Yes: a **Box**. No: Body Text.
3. Are the line breaks the content, as in verse? Yes: a poetry style. No: a block quotation or Body Text.

## Should this be a transcriber's note

1. Is it the author's words? Yes: not a note. Transcribe it. No: go to 2.
2. Does the reader need it to understand a change from print? Yes: go to 3. No: no note.
3. Is it short and tied to one place? Yes: **inline note**. No: its own paragraph, or the Transcriber's Notes page.
4. Is it an image description? Use the **Description** style.

## Which deliverable

1. Is the reader using embossed paper? Yes: a **BRF** (or **PEF** if the embosser takes it) per volume. No: go to 2.
2. Is the reader using a refreshable display that reads eBraille? Yes: consider [Make an eBraille file](output-and-embossing.md#make-an-ebraille-file), noting the exporter is experimental. Otherwise a BRF.
3. In every case, keep the **BBZ**. It is the source for any change.

Report a problem with this page: [open a GitHub issue form for this page](https://github.com/mrhunsaker/BrailleBlaster_Manual/issues/new?title=Problem%20on%20page%3A%20Decision%20guides&body=Page%3A%20decision-guides.md%0ATask%20or%20section%3A%0ABrailleBlaster%20version%20%28Help%20%3E%20About%29%3A%0AWhat%20I%20expected%3A%0AWhat%20happened%3A%0A%0ADo%20not%20include%20student%20information.). It opens outside this manual. Do not put student information in it.
