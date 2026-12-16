# Tables, images, and transcriber's notes

**Tasks in this chapter**

- [Create a table](#create-a-table)
- [Choose a table type](#choose-a-table-type)
- [Set table options and notes](#set-table-options-and-notes)
- [Type braille into a table cell](#type-braille-into-a-table-cell)
- [Edit, reformat, or delete a table](#edit-reformat-or-delete-a-table)
- [Decide how to handle an image](#decide-how-to-handle-an-image)
- [Reserve space for a graphic](#reserve-space-for-a-graphic)
- [Apply caption and description styles](#apply-caption-and-description-styles)
- [Write an image description](#write-an-image-description)
- [Add a transcriber's note](#add-a-transcribers-note)
- [Format a footnote or incidental note](#format-a-footnote-or-incidental-note)

## Create a table

**Also called:** grid, rows and columns, Table Editor

1. Put the cursor where the table should begin.
2. Go to **Insert > Table**. The Table Editor opens.
3. In the lower right, set **Rows** and **Columns**. The default is 3 by 3.
4. Type the text of each entry.
5. Optional: add emphasis or change translation with the drop-down menus on the toolbar.
6. Leave **Table type** (lower left) on **Auto** and select **Save**.

**Check:** read the Braille View. If the table is too wide or reads badly, [choose a different type](#choose-a-table-type).

**Example:**

- **Source:** a table of three columns and three rows: "Item, Price, Stock", "Pen, 2, 40" and "Ruler, 3, 15".
- **Do:** choose **Insert > Table**, set 3 rows and 3 columns, type the entries, set **Table type** to **Simple**, and select **Save**.
- **Result:** the Braille View shows each column starting in the same cell on every row, with 2 cells between columns, which is the default. Reopen the Table Editor to read **Total Width**, and check that it is no wider than the cells per line.
- **If it did not work:** see [Structure and style problems](troubleshooting.md#structure-and-style-problems), and [Choose a table type](#choose-a-table-type) if it is too wide.

**Watch out:** is it really tabular data that a reader compares across rows and columns? If not, it is probably a list. See [Apply list styles](emphasis-and-styles.md#apply-list-styles).

**Related:** [Choose a table type](tables-images-notes.md#choose-a-table-type), [Set table options and notes](tables-images-notes.md#set-table-options-and-notes), [Type braille into a table cell](tables-images-notes.md#type-braille-into-a-table-cell), [Edit, reformat, or delete a table](tables-images-notes.md#edit-reformat-or-delete-a-table)

## Choose a table type

**Also called:** simple, listed, stairstep, linear, table too wide

Use the **Table type** menu in the lower left of the Table Editor. When you pick a type, a button for its options appears beside the menu.

- **Auto.** BrailleBlaster picks. Use when: Default. Check the result.
- **Simple.** Columns and rows, with a line under the column headings. Use when: The table fits the braille page. First choice if it fits.
- **Listed.** Row headings become Cell 5 headings. Column headings start each item, followed by a colon. Use when: The table is too wide and each row is a labelled thing with several attributes.
- **Stairstep.** Each column starts at a different margin, stepping across the page. Use when: Columns form levels.
- **Linear.** Column headings go in a note before the table. Each row is one line, with colons and semicolons. Use when: None of the others fits.

**Decide:**

1. Does it fit? Add up the column widths and the spaces between. If it fits and reads clearly, use Simple.
2. Can one cell between columns or custom widths make it fit? Try that.
3. Is each row a labelled thing with attributes? Use Listed.
4. Do the columns form levels? Use Stairstep.
5. Otherwise use Linear.
6. Can a wide table be shortened without losing meaning? Never drop content without a note.

**Done when:** the table fits in the Braille View, and any note the type requires is written.

**Watch out:** Listed, Stairstep and Linear **change the print format**, so the reader must be told. BrailleBlaster adds a Transcriber's Note field for each. Do not leave the explanation out.

**Related:** [Create a table](tables-images-notes.md#create-a-table), [Set table options and notes](tables-images-notes.md#set-table-options-and-notes), [Type braille into a table cell](tables-images-notes.md#type-braille-into-a-table-cell), [Edit, reformat, or delete a table](tables-images-notes.md#edit-reformat-or-delete-a-table)

## Set table options and notes

**Simple Table Options**

- **Cells between columns:** 2 (default) or 1.
- **Guide dots:** Enabled (default) or Disabled. When enabled, dots are added only where at least two fit, and are left out after an entry that runs over onto another line. The exception is the first column when **Row headings** is enabled: there the dots follow the last line of the entry. An empty cell in the last column is filled with guide dots across the column.
- **Row headings:** when Enabled (default), material in column 2 onward starts on the same line as any runover of the column 1 heading.
- **Column widths:** Default or Custom. With Default, each column is as wide as its widest entry. If the columns do not fit, BrailleBlaster narrows them, never narrower than the longest word in the column. With Custom, a field per column shows its width in cells, and a (1) or (2) between fields shows the cells between columns. **Total Width** shows the width of the whole table. Keep it **no wider than the cells per line**.

**Create Transcriber's Note Heading** (Listed, Stairstep and Linear): adds a text field at the top of the editor, then select **OK**.

- **Listed:** 7-5 field. Default wording says the print format is changed, row headings are blocked in cell 5, column headings begin in cell 1, all headings repeat, and a colon separates headings from entries.
- **Stairstep:** 7-5 field that defaults to "Table changes as follows:", followed by fields at margins 1-1, 3-3, 5-5 and so on.
- **Linear:** a 7-5 field for the note, and a 1-3 field listing the column headings in order, with a colon after the first and semicolons after the rest.

Edit the default wording if your job needs it.

**Per-cell translation and emphasis (Table Editor toolbar)**

| The cell holds | Use | Shortcut |
| --- | --- | --- |
| Ordinary print | Nothing special | |
| Print with no contractions | **Translation > Uncontracted** | `Ctrl+Shift+T` |
| Braille already written in ASCII | **Translation > Direct** | `Ctrl+D` |
| Arithmetic or algebra | **Translation > Math** | `Ctrl+M` |
| Braille you type cell by cell | **Translation > Six Key Mode** | `Alt+X` |

**Tools menu in the Table Editor:** **Swap Columns and Rows**, **Add Emphasis to All**, **Add Math Translation to All**, **Remove All Emphasis**.

**Related:** [Create a table](tables-images-notes.md#create-a-table), [Choose a table type](tables-images-notes.md#choose-a-table-type), [Type braille into a table cell](tables-images-notes.md#type-braille-into-a-table-cell), [Edit, reformat, or delete a table](tables-images-notes.md#edit-reformat-or-delete-a-table)

## Type braille into a table cell

**When:** the table is about braille, such as print letters paired with braille cells, or you must place an exact cell.

1. Put the cursor in the cell.
2. Turn on Six Key Mode with **Translation > Six Key Mode** or `Alt+X`.
3. Press the dot keys together: `F` `D` `S` for dots 1 2 3, and `J` `K` `L` for dots 4 5 6.
4. Turn it off with `Alt+X` before ordinary print in the next cell.
5. Select **Save** and read the Braille View.

**Check:** the Table Editor shows the braille you typed, and Six Key Mode is off before you type ordinary text.

**Watch out:** it is the same setting as **Tools > Six Key Mode** in the main window. If you leave the Table Editor with it on, the next typing in the Print View will be braille.

**Related:** [Create a table](tables-images-notes.md#create-a-table), [Choose a table type](tables-images-notes.md#choose-a-table-type), [Set table options and notes](tables-images-notes.md#set-table-options-and-notes), [Edit, reformat, or delete a table](tables-images-notes.md#edit-reformat-or-delete-a-table)

## Edit, reformat, or delete a table

- **Edit:** text in a table **cannot be edited in the Print View**. Put the cursor inside the table and reopen the Table Editor. If it says "Cursor is not on table", the cursor is not on a table.
- **Reformat:** **Actions > Reformat Table** turns the table into plain text. Confirm the warning, then choose one style for all of it. **Advanced Reformat** lets you choose a different style per field.
- **Delete:** **Actions > Delete Table** removes the table and its text from the Print View completely.

**Watch out:** a table is one block. `Ctrl+Down` and `Ctrl+Up` move past the whole table in one step. **Find and Replace does not change text in tables.** Use the Table Editor.

**Related:** [Create a table](tables-images-notes.md#create-a-table), [Choose a table type](tables-images-notes.md#choose-a-table-type), [Set table options and notes](tables-images-notes.md#set-table-options-and-notes), [Type braille into a table cell](tables-images-notes.md#type-braille-into-a-table-cell)

## Decide how to handle an image

1. Is it decoration, such as a border or logo? **Omit it**, with a note if your agency requires one.
2. Can the key information be said in words? If not, go to step 4.
3. Does it only illustrate what the text already says? Write a **short description**. Otherwise write a **full description** with values and labels.
4. Does the reader need to know **where things are or how they connect**? Use a **tactile graphic** with a description for the labels.
5. Will the student produce or analyse a similar figure? A tactile graphic is likely required. Plan the page. See [Put an element on a left or right page](page-control.md#put-an-element-on-a-left-or-right-page).

**Done when:** you have chosen to omit, describe, or make a tactile graphic, and you have recorded the choice.

**Watch out:** do not omit an image the lesson depends on. If its key information cannot be put in words, it needs a tactile graphic.

**Related:** [Reserve space for a graphic](tables-images-notes.md#reserve-space-for-a-graphic), [Apply caption and description styles](tables-images-notes.md#apply-caption-and-description-styles), [Write an image description](tables-images-notes.md#write-an-image-description), [Add a transcriber's note](tables-images-notes.md#add-a-transcribers-note)

## Reserve space for a graphic

**Also called:** image placeholder, picture, tactile graphic, blank space for a figure

An image placeholder is a set of blank lines that leaves room for a tactile graphic. Each one has a number of lines, an image file and alt text.

1. Put the cursor where the graphic goes. The blank lines are inserted **before** the cursor.
2. Go to **Insert > Image Manager**. The window is titled "Insert Image Placeholder".
3. In **Number of lines**, type the number of blank lines. The label shows the largest number to use, for example `Number of lines (<25):`. It is the number of braille lines on a page with your current page settings, so it changes if you change the page size or margins. Type a smaller number, so the graphic fits on one page.
4. Select **Select Image** and choose the image file, then **Open**. Only `.jpg`, `.jpeg`, `.png`, `.pdf` and `.svg` files are shown. Until you choose one, the window says **No image selected**.
5. In **Alt Text**, describe the image.
6. Select **Insert**, or **Cancel**.

All three are required. If one is missing, BrailleBlaster shows "Please provide a number of lines, an image path, and alt text to insert an image placeholder."

**Change a placeholder later:**

1. Go to **Insert > Image Manager**. The window lists every placeholder in the document by file name.
2. Double-click the one to change, or select it with the arrow keys and press `Enter`. The guide describes only the double-click, so test the keyboard route. The cursor moves to it, the fields fill in, and **Insert** becomes **Update**. If your cursor is already on a placeholder, the button says **Update** from the start.
3. Change the lines, the image or the alt text, then select **Update**, or **Cancel**.

**View the image:** hold `Ctrl` and click the placeholder. The guide describes no keyboard route for this, so you can also open the image file directly from its folder. The image opens in the program your computer uses for that file type.

**Check:** the Print View shows the blank lines, and **Image Manager** lists the placeholder.

**Example:**

- **Source:** a figure, a diagram of the water cycle, that needs 12 blank lines.
- **Do:** choose **Insert > Image Manager**, set **Number of lines** to 12, select `water-cycle.png` with **Select Image**, type "Diagram of the water cycle" as **Alt Text**, and select **Insert**.
- **Result:** the Print View shows 12 blank lines, and **Insert > Image Manager** lists `water-cycle.png`.
- **If it did not work:** see [Messages and what they mean](messages.md#images).

**Watch out:**

- In the Style View, an asterisk beside a style name means that element holds an image.
- Saving as a PEF (**File > Export > Save BRF/PEF**) includes the attached images in the space the blank lines leave. Braille and graphics can be embossed together only on a supported embosser. At present that means ViewPlus graphics embossers.
- A NIMAS import turns image alt text into a 7-5 Transcriber's Note automatically. Check that it reads well.
- For interpoint work, see [Put an element on a left or right page](page-control.md#put-an-element-on-a-left-or-right-page) and [Add blank pages](page-control.md#add-blank-pages).

**Related:** [Decide how to handle an image](tables-images-notes.md#decide-how-to-handle-an-image), [Apply caption and description styles](tables-images-notes.md#apply-caption-and-description-styles), [Write an image description](tables-images-notes.md#write-an-image-description), [Add a transcriber's note](tables-images-notes.md#add-a-transcribers-note)

## Apply caption and description styles

1. **Highlight the entire item**: the whole caption, or the whole description.
2. Open the **Styles** menu and find the caption group (Appendix A calls it Caption Styles), or press `Ctrl+Shift+C` for the Caption loadout.
3. Choose **Caption** for the print author's text, or **Description** for yours.

**Watch out:** both use 7-5 margins. **Caption** does **not** add Transcriber's Note indicators, so add them yourself when appropriate. **Description** adds them automatically, so select the entire description first, or the symbols land in the wrong place. Never type the indicators by hand inside a Description.

**Check:** the Braille View shows 7-5 margins, with Transcriber's Note indicators around a Description.

**Related:** [Decide how to handle an image](tables-images-notes.md#decide-how-to-handle-an-image), [Reserve space for a graphic](tables-images-notes.md#reserve-space-for-a-graphic), [Write an image description](tables-images-notes.md#write-an-image-description), [Add a transcriber's note](tables-images-notes.md#add-a-transcribers-note)

## Write an image description

**Also called:** alt text, describe a picture, describe a chart

1. State the purpose. Why is the image here?
2. Choose the level: alt text (a phrase), short description (a paragraph), or long description (several paragraphs).
3. First sentence: what it is, such as "A bar chart of monthly rainfall."
4. Overview: the main point in a sentence or two.
5. Details in a **fixed order**, such as left to right and top to bottom, with numbers and units.
6. Read out any text in the image, including the title and the key.
7. Cut anything the lesson does not need and anything that is interpretation.
8. Read it aloud, or have someone who cannot see the image say what they picture.
9. Apply the **Description** style.

**Rules:** describe what is there, not what you think it means. Do not begin with "image of". Use the lesson's own words. Report values and units. Say so if the axis does not start at zero.

| The image is | Describe |
| --- | --- |
| Decoration | Usually nothing |
| An illustration of what the text says | Briefly |
| Data (chart or graph) | Type, axes, units, values, pattern |
| A diagram or model | The parts, their names, how they connect |
| A map | The area, key, features and relations |
| A photo or artwork the lesson depends on | What matters for the lesson, then visible detail |

**Done when:** someone who cannot see the image can say what it shows from your description alone.

**Watch out:** describe what is there, not what you think it means.

**Related:** [Decide how to handle an image](tables-images-notes.md#decide-how-to-handle-an-image), [Reserve space for a graphic](tables-images-notes.md#reserve-space-for-a-graphic), [Apply caption and description styles](tables-images-notes.md#apply-caption-and-description-styles), [Add a transcriber's note](tables-images-notes.md#add-a-transcribers-note)

## Add a transcriber's note

**Also called:** TN, transcriber note, note to the reader, enclosed note

**When:** the reader needs the transcriber's explanation to understand a change from the print. Words from the author are **not** notes.

Ask first:

1. Are these the author's words? Then transcribe them, no note.
2. Does the reader need it? If not, no note.
3. Is it short and tied to one place? Use an **inline note**. If not, use **its own paragraph**, or the Transcriber's Notes page. See [Use the T-Page Generator](volumes-toc-tpages.md#use-the-t-page-generator).
4. Is it an image description? Use the Description style.

**Inline note:**

1. Select the text that the note will contain.
2. Apply the **Transcriber's Note symbol** emphasis from the **Emphasis** menu. The indicators go at the start and end of the selection.

**A note in its own paragraph:**

1. **Select the whole note first**, so BrailleBlaster knows where the indicators belong.
2. Choose **Styles > Miscellaneous > Transcriber's Note**. It uses 7-5 margins and encloses each selected paragraph.

**Check:** the Braille View shows Transcriber's Note indicators around the note.

**Example:**

- **Source:** the sentence "The map shows the three regions." and your note, "The map is not reproduced."
- **Do:** put the note after the sentence, select only the note, and choose **Emphasis > Transcriber Note Symbols**.
- **Result:** the Braille View shows Transcriber's Note indicators at the start and end of the note, and none around the sentence.
- **If it did not work:** see [Notes and image problems](troubleshooting.md#notes-and-image-problems).

**Watch out:**

- Do not put note indicators around ordinary parentheses written by the author.
- A note that explains a whole table or book-wide convention may belong on the Transcriber's Notes page instead.
- Do not add a note the reader does not need.

**Related:** [Decide how to handle an image](tables-images-notes.md#decide-how-to-handle-an-image), [Reserve space for a graphic](tables-images-notes.md#reserve-space-for-a-graphic), [Apply caption and description styles](tables-images-notes.md#apply-caption-and-description-styles), [Write an image description](tables-images-notes.md#write-an-image-description), [Format a footnote or incidental note](tables-images-notes.md#format-a-footnote-or-incidental-note), [Use the T-Page Generator](volumes-toc-tpages.md#use-the-t-page-generator)

## Format a footnote or incidental note

**Also called:** footnote, endnote, note separation line, cross-reference note

1. Select the text of the note.
2. Open **Styles** and choose the note style, or press `Ctrl+Shift+N` for the Notes loadout. The styles are:

- **Footnote (1-3).** A footnote, a note to a simple table, or an endnote
- **Incidental Note with Heading (5-5).** An incidental note or cross-reference with a heading
- **Incidental Note without a Heading (7-5).** The same without a heading. Also a footnote to a listed, linear or stairstep table, and speaker's notes for slides.

3. For a footnote with more than one paragraph, format the second paragraph separately in **5-3**.
4. If an incidental note has a heading, format the heading separately as a **Cell 7 Heading**.

**Insert the note separation line:**

1. Put the cursor at the **end of the text element before** the footnote. The line goes after the element where the cursor is. If the cursor is at the start of the footnote, the line goes after the footnote.
2. Go to **Insert > Note Separation Line**.

**Check:** the Print View shows `"333333` (a quotation mark and six 3s), highlighted as Direct text.

**Watch out:**

- The Footnote style only sets margins. It does not add the separation line or move the text to the bottom of the print page.
- Do not use the Footnote style (1-3) for notes to a table in listed, linear or stairstep format. Those take 7-5 margins.

**Related:** [Add a transcriber's note](tables-images-notes.md#add-a-transcribers-note), [Use the T-Page Generator](volumes-toc-tpages.md#use-the-t-page-generator)

Further reading in the Training course (on GitHub, outside this manual): [Lesson 22, Transcriber's Notes in the Text](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/22-transcribers-notes.md), [Lesson 25, Tables](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/25-tables.md), [Lesson 27, Images and Tactile Graphics](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/27-images-and-tactile-graphics.md), and [Lesson 46, Image Description and Tactile Graphics: Methods and Resources](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/46-image-description-and-tactile-graphics-resources.md).

Report a problem with this page: [open a GitHub issue form for this page](https://github.com/mrhunsaker/BrailleBlaster_Manual/issues/new?title=Problem%20on%20page%3A%20Tables%2C%20images%2C%20and%20transcriber%27s%20notes&body=Page%3A%20tables-images-notes.md%0ATask%20or%20section%3A%0ABrailleBlaster%20version%20%28Help%20%3E%20About%29%3A%0AWhat%20I%20expected%3A%0AWhat%20happened%3A%0A%0ADo%20not%20include%20student%20information.). It opens outside this manual. Do not put student information in it.
