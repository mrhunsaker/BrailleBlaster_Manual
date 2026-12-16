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
- [Edit or remove a line number](#edit-or-remove-a-line-number)

## Start text in a chosen cell

**Also called:** indent, set cell, move text over

1. Put the cursor before the element or text you want to move.
2. Go to **Edit > Set Cell Position**.
3. Type the cell number and select **OK**.

**Check:** the text starts in the cell you chose in the Braille View.

**Watch out:** a number lower than the cell the text is already on drops the text to the next line, where it starts. The command does not work with the cursor at the end of a line. It applies to **one line** at a time.

**Related:** [Break a line without starting a new element](page-control.md#break-a-line-without-starting-a-new-element), [Add blank lines or double spacing](page-control.md#add-blank-lines-or-double-spacing), [Insert a non-breaking space](page-control.md#insert-a-non-breaking-space)

## Break a line without starting a new element

**Also called:** soft return, new line, line feed

1. Put the cursor where the break should go.
2. Go to **Edit > Line Break** (`Shift+Enter`).

The text moves to the next braille line and starts at the runover cell of the element's style. For Body Text with 3-1 margins, that is cell 1.

**Check:** the text carries on at the runover cell of the next braille line, and the Style View still shows one element.

**Watch out:** pressing `Enter` starts a **new element**, as a new paragraph does.

**Related:** [Start text in a chosen cell](page-control.md#start-text-in-a-chosen-cell), [Add blank lines or double spacing](page-control.md#add-blank-lines-or-double-spacing), [Insert a non-breaking space](page-control.md#insert-a-non-breaking-space)

## Insert a page break

**Also called:** new page, start a page, hard page break

1. Put the cursor where the new page should begin.
2. Go to **Edit > Page Break** (`Ctrl+Enter`).

Braille page numbers update by themselves.

**Check:** the Braille Preview shows the text after the cursor starting a new page.

**Watch out:** the break goes in after the cursor, so there must be text after the cursor for it to work.

**Related:** [Keep elements together](page-control.md#keep-elements-together), [Add blank pages](page-control.md#add-blank-pages), [Put an element on a left or right page](page-control.md#put-an-element-on-a-left-or-right-page), [Keep text off the page-number lines](page-control.md#keep-text-off-the-page-number-lines)

## Keep elements together

**Also called:** don't split, keep with next, heading at the bottom of a page, stranded heading

- **Don't Split.** Select the elements, then **Styles > Options > Don't Split**. It is the only option that works across elements of different styles. If the selection is longer than one braille page, the extra continues on the next page.
- **Keep With Next.** Select the element, then **Styles > Options > Keep With Next**. If the next element moves to a new page, this one moves with it. This is the usual fix for a heading stranded at the bottom of a page.

**Related:** [Insert a page break](page-control.md#insert-a-page-break), [Add blank pages](page-control.md#add-blank-pages), [Put an element on a left or right page](page-control.md#put-an-element-on-a-left-or-right-page), [Keep text off the page-number lines](page-control.md#keep-text-off-the-page-number-lines)

## Add blank lines or double spacing

**Also called:** blank line, space between paragraphs, double space, double-spaced braille

1. Select the element.
2. Go to **Styles > Options**, choose **Lines Before** or **Lines After**, and enter a value.
3. For double spacing, select the elements and choose **Styles > Options > Double Spaced**.

**Check:** the Braille View shows the blank lines or the double spacing you set.

**Watch out:** every style that starts on a new line already has a value of **1**. To get one blank line, enter **2**. A Centered Heading already uses 2 before and 2 after, so for one extra blank line before it, enter **3**. Double Spaced is basic. APH's FAQ says it applies double spacing without regard to braille rules or formatting, so check the result and do not use it where a rule asks for something else.

**Related:** [Start text in a chosen cell](page-control.md#start-text-in-a-chosen-cell), [Break a line without starting a new element](page-control.md#break-a-line-without-starting-a-new-element), [Insert a non-breaking space](page-control.md#insert-a-non-breaking-space)

## Keep text off the page-number lines

**Also called:** skip number lines, top line, bottom line

1. Select the element.
2. Go to **Styles > Options > Skip Number Lines**.
3. Choose **Top**, **Bottom**, **Both** or **None**.

The choice applies at once. A running head and guide words are always skipped automatically, even with **None**.

**Check:** the element no longer sits on the top or bottom line of the page.

**Watch out:** a running head and guide words are always skipped, whatever you choose here.

**Related:** [Insert a page break](page-control.md#insert-a-page-break), [Keep elements together](page-control.md#keep-elements-together), [Add blank pages](page-control.md#add-blank-pages), [Put an element on a left or right page](page-control.md#put-an-element-on-a-left-or-right-page)

## Put an element on a left or right page

**Also called:** facing pages, even page, odd page, interpoint, page side

**When:** a table, graphic or answer set must face other material in an interpoint volume. Left pages are even, right pages are odd.

1. Select the element.
2. Go to **Styles > Options > Page Side**.
3. Choose **Left** (even) or **Right** (odd).

If the text is already on that kind of page, it stays. If not, it moves to the next page of that kind. The setting travels with the element.

**Check:** the element starts on an even page (left) or an odd page (right) in the Braille Preview.

**Watch out:** the setting follows the element, so a later edit that moves the element can leave a blank page. Look at the page before it.

**Related:** [Insert a page break](page-control.md#insert-a-page-break), [Keep elements together](page-control.md#keep-elements-together), [Add blank pages](page-control.md#add-blank-pages), [Keep text off the page-number lines](page-control.md#keep-text-off-the-page-number-lines)

## Add blank pages

**Also called:** blank page, new page before, new page after

1. Select the element and go to **Styles > Options**.
2. Choose **New Pages Before** or **New Pages After**. The element, or the text after it, moves to a new page.
3. Press `Ctrl+Enter` before or after the element to add the blank page.

If the blank page exists so material **faces** other material, use [Page Side](#put-an-element-on-a-left-or-right-page) instead.

**Check:** the Braille Preview shows the blank page, or the element starting on a new page.

**Watch out:** if the blank page exists so material faces other material, use Page Side instead.

**Related:** [Insert a page break](page-control.md#insert-a-page-break), [Keep elements together](page-control.md#keep-elements-together), [Put an element on a left or right page](page-control.md#put-an-element-on-a-left-or-right-page), [Keep text off the page-number lines](page-control.md#keep-text-off-the-page-number-lines)

## Insert a non-breaking space

**Also called:** keep words together, stop a line break between two words

1. Press `Ctrl+Space` where the text must not split across a line.

**Check:** the two words stay together on one braille line.

**Related:** [Start text in a chosen cell](page-control.md#start-text-in-a-chosen-cell), [Break a line without starting a new element](page-control.md#break-a-line-without-starting-a-new-element), [Add blank lines or double spacing](page-control.md#add-blank-lines-or-double-spacing)

## Add a running head

**Also called:** header, page header, title at the top of every page

A running head is a line of text at the top of the braille pages.

1. Go to **Insert > Running Head**.
2. In the window, choose **Enter Title** instead of the default **No Running Head**, and type the text.
3. Select **OK**.

**Check:** the running head fits next to the **longest** print page number the document will use, including hyphenated ones. A head that fits beside "5" may not fit beside "247".

**Watch out:** no running head appears on the first transcriber page (t1) or on braille page 1.

**Related:** [Add print page numbers](page-control.md#add-print-page-numbers), [Set where braille page numbers appear](page-control.md#set-where-braille-page-numbers-appear), [Edit or delete page numbers](page-control.md#edit-or-delete-page-numbers), [Review page-number changes](page-control.md#review-page-number-changes)

## Add print page numbers

**Also called:** page indicators, print page markers, page change indicator

**A print page number:**

1. Type the print page number into the text where the print page break falls.
2. Select it and choose **Styles > Miscellaneous > Page**, or press `Ctrl+5`.
3. A page-change indicator appears across the braille page with the number at the right margin.

**A page-change indicator with no number:** put the cursor before the point where the page changed and choose **Insert > Blank Print Page Indicator**.

**Check:** the Braille Preview shows a page-change indicator with the print page number.

**Example:**

- **Source:** print page 12 begins in the middle of a paragraph, after "...and the river turns north."
- **Do:** type `12` at that point, select it, and press `Ctrl+5`.
- **Result:** the Braille Preview shows a page-change indicator with the print page number 12. Braille page numbers are unchanged.
- **If it did not work:** see [Page, volume, and front matter problems](troubleshooting.md#page-volume-and-front-matter-problems).

**Watch out:** print page numbers are not braille page numbers. Braille page numbers are added automatically.

**Related:** [Set where braille page numbers appear](page-control.md#set-where-braille-page-numbers-appear), [Edit or delete page numbers](page-control.md#edit-or-delete-page-numbers), [Review page-number changes](page-control.md#review-page-number-changes), [Add a running head](page-control.md#add-a-running-head)

## Set where braille page numbers appear

**Also called:** page number position, top right, bottom right

1. Go to **Settings > Page Numbers**.
2. For **print** page numbers, choose the position for even and odd pages. The default is top right for both. You can move them to top left, bottom left or bottom right, or have none.
3. For **braille** page numbers, choose the position for even and odd pages. The default is bottom right for both. You can move them to bottom left, top right or top left, or have none.
4. Also on this window: how continuation indicators for print pages appear, and whether you want continuing pages.
5. Select **OK**, or **Make Default** for future documents.

Your agency may have its own requirements for these.

**Check:** the Braille Preview shows the page numbers in the positions you chose.

**Related:** [Add print page numbers](page-control.md#add-print-page-numbers), [Edit or delete page numbers](page-control.md#edit-or-delete-page-numbers), [Review page-number changes](page-control.md#review-page-number-changes), [Add a running head](page-control.md#add-a-running-head)

## Edit or delete page numbers

**Also called:** change a page number, wrong page number, Page Number Dialog

1. Put the cursor anywhere on the page to change.
2. Go to **Edit > Edit Page Number** (or open the context menu with `Shift+F10` and choose it). The Page Number Dialog opens.
3. Use the tab you need:

- **Print Page Indicator.** Change a print page number. A hyphen makes a range, which opens **Runover Page Numbers**: **Combined** shows both numbers on runovers, **Implied** shows only the second. **Delete Indicator** removes the number and all its continuation indicators.
- **Print Page Number.** Change the **Continuation Letter** (later runovers update) or the **Page Number** for one instance only. Enter numbers in ASCII. **Delete Page** removes one print page number.
- **Braille Page Number.** Set the braille page number for this page. Choose whether this page carries the Running Head.
- **Page Number Type.** Switch to **Normal**, **T-page** or **P-page** from this page on.
- **Page Change List.** See [Review page-number changes](#review-page-number-changes).

4. Select **OK**.

**Check:** the Braille Preview and the Page Change List show the change you made.

**Watch out:** the page type stays until you change it again, so switch back to **Normal** after T-pages. **P-page** numbers start with "p" for preliminary pages. When you delete a print page, its number moves to the next braille page. For example, deleting c5 leaves that page without a number, and the next page, d5, becomes c5. To delete a braille page number, delete the text or blank space on that page. Changing where numbers appear is done in **Settings > Page Numbers**.

**Related:** [Add print page numbers](page-control.md#add-print-page-numbers), [Set where braille page numbers appear](page-control.md#set-where-braille-page-numbers-appear), [Review page-number changes](page-control.md#review-page-number-changes), [Add a running head](page-control.md#add-a-running-head)

## Review page-number changes

1. Open **Edit > Edit Page Number** and choose the **Page Change List** tab.
2. Use **Go To** to jump to each entry.
3. Remove stray changes with the **Delete** button at the bottom.

Do this before you finish. It is the quickest way to confirm every manual page-number change was intended.

**Done when:** every entry in the list is a change you meant to make.

**Related:** [Add print page numbers](page-control.md#add-print-page-numbers), [Set where braille page numbers appear](page-control.md#set-where-braille-page-numbers-appear), [Edit or delete page numbers](page-control.md#edit-or-delete-page-numbers), [Add a running head](page-control.md#add-a-running-head)

## Add line numbers

**Also called:** numbered lines, line numbering, number the lines of a poem or prose, cite lines

**When:** poetry or prose that a teacher cites by line.

1. Go to **Tools > Line Number Tools**. Line-number buttons appear on the toolbar.
2. Select the text, in the Style View, Breadcrumbs, or by highlighting.
3. For prose, select **Wrap Prose** (`Ctrl+F2`). For poetry, apply the **Poetic Stanza** style instead.
4. Set **Line Number** (the starting number, up to 10 digits, default 1) and **Increment by** (default 1; use 5 for every fifth line).
5. Put the cursor where a number belongs and select **Insert** (`F2`). Repeat for each numbered line.

**Check:** each numbered line shows its number in the Print View and the Braille View.

**Example:**

- **Source:** four lines of verse: "The kettle sings at dawn," "the window fogs with steam," "a cat stretches long and slow," "the morning starts to dream."
- **Do:** choose **Tools > Line Number Tools**, select the four lines, and apply the **Poetic Stanza** style. Set **Line Number** to 1 and **Increment by** to 1. Put the cursor at the start of each line and press `F2`.
- **Result:** each line you numbered shows its number in the Braille View, and the stanza keeps its Poetic Stanza margins.
- **If it did not work:** see [Structure and style problems](troubleshooting.md#structure-and-style-problems).

**Watch out:** Wrap Prose changes nothing about the text. It only lets the text display line numbers. NIMAS files may already have numbered lines. If not, add them yourself.

**Related:** [Edit or remove a line number](page-control.md#edit-or-remove-a-line-number), [Format a box, poem, or play](emphasis-and-styles.md#format-a-box-poem-or-play)

## Edit or remove a line number

1. Put the cursor in the text with the number.
2. Select **Edit Line Number** (`Ctrl+Shift+F2`).
3. Type the new number. Delete it to remove the number.
4. Select **Apply**. **Previous** and **Next** move through the others and apply each change.
5. Select **Done**.

**Check:** the number shows as you typed it, or is gone if you deleted it.

**Watch out:** **Apply** changes the line you are on and moves you to the next one, so check each before you move on.

**Related:** [Add line numbers](page-control.md#add-line-numbers), [Format a box, poem, or play](emphasis-and-styles.md#format-a-box-poem-or-play)

Further reading in the Training course (on GitHub, outside this manual): [Lesson 21, Running Heads and Page Numbering](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/21-running-heads-and-page-numbers.md), [Lesson 26, Controlling the Page with Style Options](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/26-controlling-the-page.md), and [Lesson 30, Line Numbers for Prose and Poetry](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/30-line-numbers.md).

Report a problem with this page: [open a GitHub issue form for this page](https://github.com/mrhunsaker/BrailleBlaster_Manual/issues/new?title=Problem%20on%20page%3A%20Page%20control%2C%20page%20numbers%2C%20and%20line%20numbers&body=Page%3A%20page-control.md%0ATask%20or%20section%3A%0ABrailleBlaster%20version%20%28Help%20%3E%20About%29%3A%0AWhat%20I%20expected%3A%0AWhat%20happened%3A%0A%0ADo%20not%20include%20student%20information.). It opens outside this manual. Do not put student information in it.
