# Page control, page numbers, and line numbers

Almost every option here answers a question about the **braille page**, not the print page. Attach the instruction to the element, not to a page number, so it keeps working after later edits.

**Tasks in this chapter**

- [Start text in a chosen cell](#start-text-in-a-chosen-cell)
- [Break a line without starting a new element](#break-a-line-without-starting-a-new-element)
- [Insert a page break](#insert-a-page-break)
- [Keep elements together](#keep-elements-together)
- [Add blank lines or double spacing](#add-blank-lines-or-double-spacing)
- [Keep text off the page-number lines](#keep-text-off-the-page-number-lines)
- [Put an element on a left or right page](#put-an-element-on-a-left-or-right-page)
- [Add blank pages](#add-blank-pages)
- [Insert a non-breaking space](#insert-a-non-breaking-space)
- [Add a running head](#add-a-running-head)
- [Add print page numbers](#add-print-page-numbers)
- [Set where braille page numbers appear](#set-where-braille-page-numbers-appear)
- [Edit or delete page numbers](#edit-or-delete-page-numbers)
- [Review page-number changes](#review-page-number-changes)
- [Add line numbers](#add-line-numbers)

## Start text in a chosen cell

1. Put the cursor before the element or text you want to move.
2. Go to **Edit > Set Cell Position**.
3. Type the cell number and select **OK**.

**Watch out:** a number lower than the cell the text is already on drops the text to the next line, where it starts. The command does not work with the cursor at the end of a line. It applies to **one line** at a time.

## Break a line without starting a new element

1. Put the cursor where the break should go.
2. Go to **Edit > Line Break** (`Shift+Enter`).

The text moves to the next braille line and starts at the runover cell of the element's style. For Body Text with 3-1 margins, that is cell 1.

**Watch out:** pressing `Enter` starts a **new element**, as a new paragraph does.

## Insert a page break

1. Put the cursor where the new page should begin.
2. Go to **Edit > Page Break** (`Ctrl+Enter`).

The break goes in after the cursor, so there **must be text after the cursor** for it to work. Braille page numbers update by themselves.

## Keep elements together

- **Don't Split.** Select the elements, then **Styles > Options > Don't Split**. It is the only option that works across elements of different styles. If the selection is longer than one braille page, the extra continues on the next page.
- **Keep With Next.** Select the element, then **Styles > Options > Keep With Next**. If the next element moves to a new page, this one moves with it. This is the usual fix for a heading stranded at the bottom of a page.

## Add blank lines or double spacing

1. Select the element.
2. Go to **Styles > Options**, choose **Lines Before** or **Lines After**, and enter a value.
3. For double spacing, select the elements and choose **Styles > Options > Double Spaced**.

**Watch out:** every style that starts on a new line already has a value of **1**. To get one blank line, enter **2**. A Centered Heading already uses 2 before and 2 after, so for one extra blank line before it, enter **3**.

## Keep text off the page-number lines

1. Select the element.
2. Go to **Styles > Options > Skip Number Lines**.
3. Choose **Top**, **Bottom**, **Both** or **None**.

The choice applies at once. A running head and guide words are always skipped automatically, even with **None**.

## Put an element on a left or right page

**When:** a table, graphic or answer set must face other material in an interpoint volume. Left pages are even, right pages are odd.

1. Select the element.
2. Go to **Styles > Options > Page Side**.
3. Choose **Left** (even) or **Right** (odd).

If the text is already on that kind of page, it stays. If not, it moves to the next page of that kind. The setting travels with the element.

## Add blank pages

1. Select the element and go to **Styles > Options**.
2. Choose **New Pages Before** or **New Pages After**. The element, or the text after it, moves to a new page.
3. Press `Ctrl+Enter` before or after the element to add the blank page.

If the blank page exists so material **faces** other material, use [Page Side](#put-an-element-on-a-left-or-right-page) instead.

## Insert a non-breaking space

1. Press `Ctrl+Space` where the text must not split across a line.

## Add a running head

A running head appears at the top of every braille page except the first transcriber page (t1) and braille page 1.

1. Go to **Insert > Running Head**.
2. In the window, choose **Enter Title** instead of the default **No Running Head**, and type the text.
3. Select **OK**.

**Check:** the running head fits next to the **longest** print page number the document will use, including hyphenated ones. A head that fits beside "5" may not fit beside "247".

## Add print page numbers

**A print page number:**

1. Type the print page number into the text where the print page break falls.
2. Select it and choose **Styles > Miscellaneous > Page**, or press `Ctrl+5`. The **Tools** menu also has **Convert to Print Page Number**.
3. A page-change indicator appears across the braille page with the number at the right margin.

**A page-change indicator with no number:** put the cursor before the point where the page changed and choose **Insert > Blank Print Page Indicator**.

**Watch out:** print page numbers are not braille page numbers. Braille page numbers are added automatically.

## Set where braille page numbers appear

1. Go to **Settings > Page Numbers**.
2. Choose where braille page numbers show, or remove them from the layout.

## Edit or delete page numbers

1. Put the cursor anywhere on the page to change.
2. Go to **Edit > Edit Page Number** (or right-click and choose it). The Page Number Dialog opens.
3. Use the tab you need:

| Tab | What it does |
| --- | --- |
| **Print Page Indicator** | Change a print page number. A hyphen makes a range, which opens **Runover Page Numbers**: **Combined** shows both numbers on runovers, **Implied** shows only the second. **Delete Indicator** removes the number and all its continuation indicators. |
| **Print Page Number** | Change the **Continuation Letter** (later runovers update) or the **Page Number** for one instance only. Enter numbers in ASCII. **Delete Page** removes one print page number. |
| **Braille Page Number** | Set the braille page number for this page. Choose whether this page carries the Running Head. |
| **Page Number Type** | Switch to **Normal**, **T-page** or **P-page** from this page on. |
| **Page Change List** | See [Review page-number changes](#review-page-number-changes). |

4. Select **OK**.

**Watch out:** the page type stays until you change it again, so switch back to **Normal** after T-pages. To delete a braille page number, delete the text or blank space on that page. Changing where numbers appear is done in **Settings > Page Numbers**.

## Review page-number changes

1. Open **Edit > Edit Page Number** and choose the **Page Change List** tab.
2. Use **Go To** to jump to each entry.
3. Remove stray changes with the **Delete** button at the bottom.

Do this before you finish. It is the quickest way to confirm every manual page-number change was intended.

## Add line numbers

**When:** poetry or prose that a teacher cites by line.

1. Go to **Tools > Line Number Tools**. Line-number buttons appear on the toolbar.
2. Select the text, in the Style View, Breadcrumbs, or by highlighting.
3. For prose, click **Wrap Prose** (`Ctrl+F2`). For poetry, apply the **Poetic Stanza** style instead.
4. Set **Line Number** (the starting number, up to 10 digits, default 1) and **Increment by** (default 1; use 5 for every fifth line).
5. Put the cursor where a number belongs and click **Insert** (`F2`). Repeat for each numbered line.

**Edit or remove a number:**

1. Click in the text with the number.
2. Click **Edit Line Number** (`Ctrl+Shift+F2`).
3. Type the new number. Delete it to remove the number.
4. Click **Apply**. **Previous** and **Next** move through the others and apply each change.
5. Click **Done**.

**Watch out:** Wrap Prose changes nothing about the text. It only lets the text display line numbers. NIMAS files may already have numbered lines. If not, add them yourself.

Further reading: Training [Lesson 21](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/21-running-heads-and-page-numbers.md), [26](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/26-controlling-the-page.md), [30](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/30-line-numbers.md).
