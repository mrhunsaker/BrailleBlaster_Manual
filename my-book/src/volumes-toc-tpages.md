# Volumes, table of contents, and T-pages

Do these **last**, in this order: volume breaks, then the TOC, then the T-pages. The TOC must reflect the final volumes, and the T-pages are placed by volume.

> [!WARNING]
> **Debug menu.** These tools are not described in the BrailleBlaster 3.3 User Guide. The Training course reports that in current 3.x source they sit in a hidden **Debug** menu, shown by pressing ``Ctrl+Shift+` `` in the Print View. The steps below come from the older January 2021 User Guide, as summarized in the Training course, so they may be out of date for 3.3. APH's website still lists splitting books into volumes as a BrailleBlaster feature. These tools may be unfinished, so **proofread everything they make**. If the menu is missing or a tool fails, use the by-hand methods below.

**Tasks in this chapter**

- [Plan volume breaks](#plan-volume-breaks)
- [Insert a volume break](#insert-a-volume-break)
- [Build a TOC with the TOC Builder](#build-a-toc-with-the-toc-builder)
- [Build a TOC by hand](#build-a-toc-by-hand)
- [Use the T-Page Generator](#use-the-t-page-generator)
- [Build T-pages by hand](#build-t-pages-by-hand)

## Plan volume breaks

1. Measure first. See [Estimate size and volumes](output-and-embossing.md#estimate-size-and-volumes).
2. Start from your agency's sheets per volume. The training guide uses 35 to 50 sheets, but this is an agency decision, not a rule.
3. Prefer a natural boundary: the end of a chapter, a major section, or a complete table or exercise set. If a chapter ends at sheet 48, end the volume there rather than split it at sheet 40.
4. Note candidate break points on the Volume Plan job aid.

**Done when:** each candidate break is on the Volume Plan, with the reason.

**Related:** [Insert a volume break](volumes-toc-tpages.md#insert-a-volume-break), [Build a TOC with the TOC Builder](volumes-toc-tpages.md#build-a-toc-with-the-toc-builder), [Build a TOC by hand](volumes-toc-tpages.md#build-a-toc-by-hand), [Use the T-Page Generator](volumes-toc-tpages.md#use-the-t-page-generator), [Build T-pages by hand](volumes-toc-tpages.md#build-t-pages-by-hand)

## Insert a volume break

**Also called:** split into volumes, end of volume, break up a book

1. Put the cursor where the break goes. The break is inserted **before** the cursor. Everything before it is one volume, everything after is the next.
2. Open **Volume Manager > Insert** and choose the type: **Normal** (End of Volume), **Preliminary** (End of Preliminary Volume) or **Supplementary** (End of Supplementary Volume). Your agency decides which.
3. Check the placement in the Braille Preview.

**Best cursor position:** on a print page indicator, which puts the break before that indicator. If the print page starts at the top of a braille page with no indicator, put the cursor at the start of that page's first element. The break lands on the previous braille page.

**Fix a mistake:** use **Change Volume Type** or **Delete Current Volume**. Delete works only if a break already exists.

**Check:** the Braille Preview shows the break where you put it, with the right text on each side.

**Example:**

- **Source:** a four-chapter book. You want Chapters 1 and 2 in volume 1, and Chapters 3 and 4 in volume 2.
- **Do:** put the cursor on the print page indicator at the start of Chapter 3, then choose **Volume Manager > Insert** and **Normal**.
- **Result:** the Braille Preview shows the break just before Chapter 3. This tool is not in the 3.3 guide, so check the placement before you go on.
- **If it did not work:** see [Page, volume, and front matter problems](troubleshooting.md#page-volume-and-front-matter-problems).

**Watch out:** do not type "End of Volume" yourself. The real break records which text belongs to which volume, which the TOC Builder, T-Page Generator and BRF saving all use.

**Related:** [Plan volume breaks](volumes-toc-tpages.md#plan-volume-breaks), [Build a TOC with the TOC Builder](volumes-toc-tpages.md#build-a-toc-with-the-toc-builder), [Build a TOC by hand](volumes-toc-tpages.md#build-a-toc-by-hand), [Use the T-Page Generator](volumes-toc-tpages.md#use-the-t-page-generator), [Build T-pages by hand](volumes-toc-tpages.md#build-t-pages-by-hand)

## Build a TOC with the TOC Builder

**Also called:** table of contents, contents page, make a table of contents

**Before you start:** remove emphasis that should not carry into the TOC, delete bullets, format non-TOC elements such as sidebars, and insert the volume breaks.

1. Open the **TOC Builder**. A TOC toolbar appears.
2. Select the text of an entry and select **TOC Entry** (`F4`). Margins, blank lines and guide dots are applied. A multi-level list becomes a multi-level TOC, and headings become TOC headings.
3. For custom levels, tick **Override Margin** and enter the indent and runover cells.
4. For headings that repeat when referenced in another volume, use the **Headings** menu: Centered, Centered NB (no blank lines), Cell 5 or Cell 7.
5. To turn numbers into page numbers with guide dots, tick **Find Page** and enter any **Page Prefix**. Page numbers with letters, such as C13 or G5, are not found automatically. Use the **Page Number** tool on the highlighted text.
6. At each place the TOC should divide, select **Volume Split**. It inserts the text "TOC Volume Split Placeholder".
7. Select **Disperse to Volumes**. Each volume keeps only its own entries and headings.

**Check:** volume numbers and braille page numbers in the TOC match the Braille Preview. Proofread the TOC in the Braille View.

**Watch out:** **Disperse to Volumes** before any volumes exist gives a warning to create volumes first. A TOC built before the volume breaks will not match them. Insert the breaks, then rebuild.

**Related:** [Plan volume breaks](volumes-toc-tpages.md#plan-volume-breaks), [Insert a volume break](volumes-toc-tpages.md#insert-a-volume-break), [Build a TOC by hand](volumes-toc-tpages.md#build-a-toc-by-hand), [Use the T-Page Generator](volumes-toc-tpages.md#use-the-t-page-generator), [Build T-pages by hand](volumes-toc-tpages.md#build-t-pages-by-hand)

## Build a TOC by hand

**Also called:** table of contents, contents page, make a table of contents

1. Decide the break points with the Volume Plan. **File > Export > Save BRF/PEF** makes a BRF for each volume your document defines. If your version does not define volumes, save separate documents, one per volume.
2. Type the entries as a list using the [list styles](emphasis-and-styles.md#apply-list-styles).
3. Add the braille page numbers yourself. Confirm each in the Braille Preview with **Navigate > Go To Page** (`Ctrl+G`).
4. Add the volume number beside each entry.
5. Re-check page and volume numbers after **any** change that moves text.

Build it **last**. A hand-built TOC is the most error-prone part of a job.

**Check:** every braille page number and volume number in the TOC matches the Braille Preview.

**Example:**

- **Source:** your TOC says Chapter 3 begins on braille page 52.
- **Do:** press `Ctrl+G`, choose **Braille page**, type 52, and select **Go To**.
- **Result:** the cursor lands on the Chapter 3 heading. If it lands on the last page of Chapter 2 or the second page of Chapter 3, the entry is wrong. Correct it, then recheck every entry after it.
- **If it did not work:** see [Page, volume, and front matter problems](troubleshooting.md#page-volume-and-front-matter-problems).

**Watch out:** re-check all of them after any change that moves text.

**Related:** [Plan volume breaks](volumes-toc-tpages.md#plan-volume-breaks), [Insert a volume break](volumes-toc-tpages.md#insert-a-volume-break), [Build a TOC with the TOC Builder](volumes-toc-tpages.md#build-a-toc-with-the-toc-builder), [Use the T-Page Generator](volumes-toc-tpages.md#use-the-t-page-generator), [Build T-pages by hand](volumes-toc-tpages.md#build-t-pages-by-hand)

## Use the T-Page Generator

**Also called:** title page, Special Symbols page, Transcriber's Notes page, front matter

T-pages are transcriber-generated pages, numbered t1, t2 and so on. They include the title page, the Special Symbols page and the Transcriber's Notes page.

**Before you open it:** finish the whole transcription and the volume breaks. Special symbols are arranged by volume.

1. Open the **T-Page Generator**. It has four tabs: **Title Page 1**, **Title Page 2**, **Special Symbols** and **Transcriber's Notes**.
2. On the title page tabs, type the title, author or editor, edition and any production information the job needs. The **Emphasis**, **Translation**, **Margin** and **Settings** (centering) menus adjust the text. The default margin is 1-3.
3. On **Special Symbols**, let the generator search the document for special symbols. Review the list. Remove entries that do not occur, and check each description and braille form.
4. On **Transcriber's Notes**, write book-wide conventions once, for example how colours are shown, and explain every transcriber-defined typeform.
5. Use **Previous Volume** and **Next Volume** to work volume by volume. **Copy Current Volume** copies what you entered to all volumes.
6. Select **OK** to save, or **Cancel** to close without saving.

**Check:** T-pages are numbered t1, t2, and the body starts at page 1. Proofread each page in the Braille View.

**Watch out:** make every edit to a T-page **inside the generator**. If you edit a generated page in the Print View and reopen the generator, those edits are lost.

**Which note goes where:** an inline note explains something where it occurs. The Transcriber's Notes page sets a convention for the whole book. Do not repeat a book-wide convention in the body.

**Related:** [Add a transcriber's note](tables-images-notes.md#add-a-transcribers-note), [Format a footnote or incidental note](tables-images-notes.md#format-a-footnote-or-incidental-note), [Plan volume breaks](volumes-toc-tpages.md#plan-volume-breaks), [Insert a volume break](volumes-toc-tpages.md#insert-a-volume-break), [Build a TOC with the TOC Builder](volumes-toc-tpages.md#build-a-toc-with-the-toc-builder), [Build a TOC by hand](volumes-toc-tpages.md#build-a-toc-by-hand)

## Build T-pages by hand

1. Put the cursor where the page belongs and type its text. Use centered text for title lines, Body Text for ordinary lines, and **Styles > Miscellaneous > Transcriber's Note** for the notes page. Select the whole set of text first, since the style adds the indicators.
2. Press `Ctrl+Enter` (**Edit > Page Break**) after each page.
3. Number them as T-pages: **Edit > Edit Page Number**, then the **Page Number Type** tab, then **T-page**. Switch back to **Normal** for the body.
4. Check in the Braille Preview and **Navigate > Go To Page** that the pages are t1, t2 and the body is page 1.
5. Keep a list of every symbol and typeform as you work, so the Special Symbols page is complete.

**Check:** the pages are numbered t1, t2 and so on, and the body starts at page 1.

**Example:**

- **Source:** a title page of two lines, "Sample Science Book" and "Grade 5 Edition".
- **Do:** type the lines on the first page, press `Ctrl+Enter`, then choose **Edit > Edit Page Number**, the **Page Number Type** tab and **T-page**. At the first body page, set the type back to **Normal**.
- **Result:** the Braille Preview numbers the title page t1, and the body starts at page 1.
- **If it did not work:** see [Page, volume, and front matter problems](troubleshooting.md#page-volume-and-front-matter-problems).

**Watch out:** switch the page type back to Normal after the T-pages.

**Related:** [Plan volume breaks](volumes-toc-tpages.md#plan-volume-breaks), [Insert a volume break](volumes-toc-tpages.md#insert-a-volume-break), [Build a TOC with the TOC Builder](volumes-toc-tpages.md#build-a-toc-with-the-toc-builder), [Build a TOC by hand](volumes-toc-tpages.md#build-a-toc-by-hand), [Use the T-Page Generator](volumes-toc-tpages.md#use-the-t-page-generator)

Further reading in the Training course (on GitHub, outside this manual): [Lesson 23, The TOC Tool and Distributing a TOC Among Volumes](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/23-toc-and-volumes.md), [Lesson 24, The T-Page Generator](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/24-t-page-generator.md), and [Lesson 45, Page Geometry and Sizing Volumes](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/45-page-geometry-and-volume-sizing.md).

Report a problem with this page: [open a GitHub issue form for this page](https://github.com/mrhunsaker/BrailleBlaster_Manual/issues/new?title=Problem%20on%20page%3A%20Volumes%2C%20table%20of%20contents%2C%20and%20T-pages&body=Page%3A%20volumes-toc-tpages.md%0ATask%20or%20section%3A%0ABrailleBlaster%20version%20%28Help%20%3E%20About%29%3A%0AWhat%20I%20expected%3A%0AWhat%20happened%3A%0A%0ADo%20not%20include%20student%20information.). It opens outside this manual. Do not put student information in it.
