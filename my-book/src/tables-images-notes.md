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

## Create a table

1. Put the cursor where the table should begin.
2. Go to **Insert > Table**. The Table Editor opens.
3. In the lower right, set **Rows** and **Columns**. The default is 3 by 3.
4. Type the text of each entry.
5. Optional: add emphasis or change translation with the drop-down menus on the toolbar.
6. Leave **Table type** (lower left) on **Auto** and select **Save**.

**Check:** read the Braille View. If the table is too wide or reads badly, [choose a different type](#choose-a-table-type).

**Watch out:** is it really tabular data that a reader compares across rows and columns? If not, it is probably a list. See [Apply list styles](emphasis-and-styles.md#apply-list-styles).

## Choose a table type

Use the **Table type** menu in the lower left of the Table Editor. When you pick a type, a button for its options appears beside the menu.

| Type | How it looks | Use when |
| --- | --- | --- |
| **Auto** | BrailleBlaster picks | Default. Check the result. |
| **Simple** | Columns and rows, with a line under the column headings | The table fits the braille page. First choice if it fits. |
| **Listed** | Row headings become Cell 5 headings. Column headings start each item, followed by a colon. | The table is too wide and each row is a labelled thing with several attributes. |
| **Stairstep** | Each column starts at a different margin, stepping across the page | Columns form levels. |
| **Linear** | Column headings go in a note before the table. Each row is one line, with colons and semicolons. | None of the others fits. |

**Decide:**

1. Does it fit? Add up the column widths and the spaces between. If it fits and reads clearly, use Simple.
2. Can one cell between columns or custom widths make it fit? Try that.
3. Is each row a labelled thing with attributes? Use Listed.
4. Do the columns form levels? Use Stairstep.
5. Otherwise use Linear.
6. Can a wide table be shortened without losing meaning? Never drop content without a note.

**Watch out:** Listed, Stairstep and Linear **change the print format**, so the reader must be told. BrailleBlaster adds a Transcriber's Note field for each. Do not leave the explanation out.

## Set table options and notes

**Simple Table Options**

- **Cells between columns:** 2 (default) or 1.
- **Guide dots:** Enabled (default) or Disabled.
- **Row headings:** when Enabled (default), material in column 2 onward starts on the same line as any runover of the column 1 heading.
- **Column widths:** Default or Custom. With Custom, a field per column shows its cells. **Total Width** shows the whole table. Keep it **no wider than the cells per line**.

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

## Type braille into a table cell

**When:** the table is about braille, such as print letters paired with braille cells, or you must place an exact cell.

1. Put the cursor in the cell.
2. Turn on Six Key Mode with **Translation > Six Key Mode** or `Alt+X`.
3. Press the dot keys together: `F` `D` `S` for dots 1 2 3, and `J` `K` `L` for dots 4 5 6.
4. Turn it off with `Alt+X` before ordinary print in the next cell.
5. Select **Save** and read the Braille View.

**Watch out:** it is the same setting as **Tools > Six Key Mode** in the main window. If you leave the Table Editor with it on, the next typing in the Print View will be braille.

## Edit, reformat, or delete a table

- **Edit:** text in a table **cannot be edited in the Print View**. Put the cursor inside the table and reopen the Table Editor. If it says "Cursor is not on table", the cursor is not on a table.
- **Reformat:** **Actions > Reformat Table** turns the table into plain text. Confirm the warning, then choose one style for all of it. **Advanced Reformat** lets you choose a different style per field.
- **Delete:** **Actions > Delete Table** removes the table and its text from the Print View completely.

**Watch out:** a table is one block. `Ctrl+Down` and `Ctrl+Up` move past the whole table in one step.

## Decide how to handle an image

1. Is it decoration, such as a border or logo? **Omit it**, with a note if your agency requires one.
2. Can the key information be said in words? If not, go to step 4.
3. Does it only illustrate what the text already says? Write a **short description**. Otherwise write a **full description** with values and labels.
4. Does the reader need to know **where things are or how they connect**? Use a **tactile graphic** with a description for the labels.
5. Will the student produce or analyse a similar figure? A tactile graphic is likely required. Plan the page. See [Put an element on a left or right page](page-control.md#put-an-element-on-a-left-or-right-page).

## Reserve space for a graphic

1. Put the cursor where the graphic goes. The blank lines go in **before** the cursor.
2. Go to **Insert > Image Manager**. The window is titled "Insert Image Placeholder".
3. In **Number of lines**, enter the number needed. It must be **less than the lines on a braille page**, so under 25 in the default setup.
4. Optional: click **Select Image**, choose a file, and type **Alt Text**.
5. Click **Insert**, or **Cancel**.

**Edit it later:** put the cursor in the placeholder and open **Insert > Image Manager** again. The button now says **Update**.

**Watch out:** attaching an image file lets the braille and the graphic emboss together, but at present only **ViewPlus graphics embossers** are supported. A NIMAS import turns image alt text into a 7-5 Transcriber's Note automatically. Check that it reads well.

## Apply caption and description styles

1. **Highlight the entire item**: the whole caption, or the whole description.
2. Open **Styles** and find **Caption Styles**.
3. Choose **Caption** for the print author's text, or **Description** for yours.

**Why this matters:** both use 7-5 margins. **Caption** does **not** add Transcriber's Note indicators. **Description** wraps the text in them automatically, so select the entire item first. Never type the indicators by hand inside a Description.

## Write an image description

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

## Add a transcriber's note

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

**Watch out:**

- Do not put note indicators around ordinary parentheses written by the author.
- A note that explains a whole table or book-wide convention may belong on the Transcriber's Notes page instead.
- Do not add a note the reader does not need.

Further reading: Training [Lesson 22](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/22-transcribers-notes.md), [25](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/25-tables.md), [27](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/27-images-and-tactile-graphics.md), [46](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/46-image-description-and-tactile-graphics-resources.md).
