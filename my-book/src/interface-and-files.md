# Interface, navigation, and files

**Tasks in this chapter**

- [Check your version](#check-your-version)
- [Show, hide, and rearrange views](#show-hide-and-rearrange-views)
- [Turn Breadcrumbs on or off](#turn-breadcrumbs-on-or-off)
- [Show braille as ASCII or as cells](#show-braille-as-ascii-or-as-cells)
- [Open the Braille Preview](#open-the-braille-preview)
- [Move around a document](#move-around-a-document)
- [Make the screen comfortable](#make-the-screen-comfortable)
- [Create, open, save, and close files](#create-open-save-and-close-files)
- [Work with several documents](#work-with-several-documents)
- [Show the Debug menu](#show-the-debug-menu)
- [Paste text from another program](#paste-text-from-another-program)

## Check your version

1. Go to **Help > About BrailleBlaster**.
2. Note the version. Put it in any problem report.

**Also useful:** **Help > View Log** lets you view or save the error log for APH support. **Help > Check For Updates** looks for a new release.

**Watch out:** **Help > Reset BB** deletes all user data, including saved translation corrections, page settings and font size. Use it only if APH support tells you to.

## Show, hide, and rearrange views

**When:** you want a different mix of Print, Braille and Style Views on screen.

1. Go to **View > Toggle Views**. A check mark shows each open view.
2. Clear a view's check to hide it, or check it to show it. `Alt+P` toggles the Print View.
3. To reorder, go to **View > Toggle Views > Rearrange Views**, select a view, and use **Move Up** or **Move Down**. Views appear left to right in list order.

**Check:** the views you want are showing, in the order you want.

**Watch out:** a view you hide and show again returns on the right-hand side. At least one view must stay on. You edit text only in the Print View.

## Turn Breadcrumbs on or off

1. Go to **View > Toggle Views > Breadcrumbs**.

Breadcrumbs list every style that wraps the text at the cursor, outermost first. A container style has the word **CONTAINER** in front. Screen-reader users: see [Breadcrumbs can be noisy](accessibility.md#breadcrumbs-can-be-noisy).

## Show braille as ASCII or as cells

1. Go to **View > View Braille** to switch it on or off.
2. When it is off, the Braille View and Braille Preview show ASCII characters instead of braille cells.

This changes only how you look at the document. It does not change the document.

## Open the Braille Preview

1. Go to **File > Braille Preview** (`Alt+Home`).
2. To move through it, use **Navigate > Go To Page** (`Ctrl+G`). Choose one of three page types:
   - **Print page:** the number at the top right of a braille page.
   - **Braille page:** the number at the bottom right. It includes T-pages and P-pages.
   - **Ordinal page:** the page's place in the whole document.
3. Use the **Find** box to search. Tick **Six Key** to search in six-key input. **Uppercase** appears when a BRF is loaded, because some BRFs use uppercase ASCII and some lowercase.
4. Read the status line for the page, line and cell of the cursor.

**Watch out:**

- Pages show in **2 Page View**, with even pages on the left and odd on the right. Turn it off with **View > 2 Page View** for single-sided work.
- A BRF opened in BrailleBlaster appears here and **cannot be edited**. To change the braille, change the source and export again.

## Move around a document

| To go to | Do this |
| --- | --- |
| Next or previous element | `Ctrl+Down` or `Ctrl+Up` (**Navigate** menu) |
| Start or end of the document | `Ctrl+Home` or `Ctrl+End` |
| A page | `Ctrl+G` (**Navigate > Go To Page**), then pick print, braille or ordinal |
| Next or previous page | `Page Down` or `Page Up` |
| A section of a NIMAS book | `Alt+End` opens the **Book Tree** |
| A saved place | **Navigate > Bookmarks** (version 3.2 and later) |
| A word | `Ctrl+F`, then see [Find and replace](translation-and-editing.md#find-and-replace-text) |

An element is one block in the Style View, such as a paragraph, a heading or a whole table. In a document with volumes, **Go To Page** can search within one volume.

## Make the screen comfortable

1. Font size: **View > Increase Font Size** or **Decrease Font Size**, or `Ctrl` with the plus or minus key.
2. Icon size: **View > Icon Size**, then Small, Medium or Large.
3. Toolbar groups: **View > Toolbar**, then tick the groups you want.

**Watch out:** every toolbar group is on by default except **View** and **Math**. Turn on **View > Toolbar > Math** before any math work. **Math > Math Help** lists what each math button does.

## Create, open, save, and close files

| Task | Do this |
| --- | --- |
| New document | **File > New** (`Ctrl+N`) |
| Open | **File > Open** (`Ctrl+O`). The list below shows the types it accepts. |
| Save | **File > Save** (`Ctrl+S`) |
| Save a new copy | **File > Save As** (`Ctrl+Shift+S`) |
| Close the document | `Ctrl+W` |
| Quit | `Alt+F4` |
| Reopen a recent file | **File > Recent Document** |
| Print the Print View to a printer | **File > Print** (`Ctrl+P`) |
| Emboss | **File > Emboss** (`Ctrl+E`). See [Output](output-and-embossing.md#emboss-a-document). |

**File > Open** accepts BBX and BBZ, BRF (preview only), BRL, Word (`.docx`), EPUB, HTML and XHTML, Markdown, OpenDocument (`.odt`), LaTeX (`.tex`), plain text, and NIMAS XML or ZIP. See [Open and import](open-and-import.md).

**Watch out:**

- In 3.3 everything you save is a **BBZ**. A BBZ is a zipped NIMAS file set that keeps images with the document. **Save As** makes a new file and leaves the original alone.
- BrailleBlaster 3.3 opens older **BBX** files, including ones from 1.x and 2.0, but no longer saves BBX.
- **File > Print** sends the Print View to a printer. It does not emboss.

## Work with several documents

1. Open each file as usual. Up to 10 documents can be open, each on its own tab named for its file.
2. Move between them with `F6` (next) and `Shift+F6` (previous), or **Window > Next Document** and **Previous Document**.

## Show the Debug menu

**When:** you need the TOC Builder, T-Page Generator, Volume Manager, Alphabetic Reference tools, or **Export to eBraille**.

1. In the Print View, press ``Ctrl+Shift+` `` (the backtick key).
2. Look for **Debug** in the menu bar. Press the same keys again to hide it.

> [!WARNING]
> **Debug menu.** In current 3.x these tools are hidden and not described in the 3.x User Guide, so they may be unfinished. Proofread everything they make. If the menu is missing or a tool fails, use the by-hand method in [Volumes, TOC, and T-pages](volumes-toc-tpages.md#build-a-toc-by-hand).

## Paste text from another program

1. Copy in the other program and paste with `Ctrl+V`.
2. Expect all of it to arrive as **Body Text** with 3-1 margins: first line in cell 3, runovers in cell 1. Characters that are not on the keyboard are kept.
3. Apply real styles. See [Emphasis and styles](emphasis-and-styles.md#apply-a-style).

Further reading: [Training Lesson 1](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/01-navigating-the-interface.md).
