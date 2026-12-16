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
- [Use bookmarks](#use-bookmarks)
- [Insert, edit, and follow links](#insert-edit-and-follow-links)

## Check your version

**Also called:** version number, About BrailleBlaster, which version am I running

1. Go to **Help > About BrailleBlaster**. It shows the versions of BrailleBlaster, LibLouis, Pandoc and Java, and the name and version of your operating system.
2. Note them. Put them in any problem report.

**Also useful:**

- **Help > BrailleBlaster User Guide** (`F1`) opens the guide in your web browser from a copy installed with BrailleBlaster, so it works offline. The latest version is [the online BrailleBlaster 3.3 User Guide](https://aphtech.github.io/brailleblaster-docs/).
- **Help > Check For Updates** looks for a new release.
- **Help > View Log** lets you view or save the error log for APH support.
- In a terminal, `brailleblaster-cli --version` prints the version, build commit and build date.

**Check:** the About window lists the versions of BrailleBlaster, LibLouis, Pandoc and Java, and your operating system.

**Watch out:** **Help > Reset BB** deletes all user data, including translation changes, page settings and font size. It exists for update conflicts, for example when documents will not open after an update that the previous version handled. Use it only if an APH employee tells you to.

## Show, hide, and rearrange views

**Also called:** windows, panes, panels, layout, Print View, Braille View, Style View

**When:** you want a different mix of Print, Braille and Style Views on screen.

1. Go to **View > Toggle Views**. A check mark shows each open view.
2. Clear a view's check to hide it, or check it to show it. `Alt+P` toggles the Print View.
3. To reorder, go to **View > Toggle Views > Rearrange Views**, select a view, and use **Move Up** or **Move Down**. Views appear left to right in list order.

**Check:** the views you want are showing, in the order you want.

**Watch out:** a view you hide and show again returns on the right-hand side. At least one view must stay on. You edit text only in the Print View.

## Turn Breadcrumbs on or off

**Also called:** style bar, where am I, style path, style trail

1. Go to **View > Toggle Views > Breadcrumbs**.

Breadcrumbs list every style that wraps the text at the cursor, outermost first. A container style has the word **CONTAINER** in front. Screen-reader users: see [Breadcrumbs can be noisy](accessibility.md#breadcrumbs-can-be-noisy).

**Check:** the Breadcrumbs bar shows the styles around the cursor, or is gone.

## Show braille as ASCII or as cells

**Also called:** simulated braille, dots or letters, braille display of the text

1. Go to **View > View Braille** to switch it on or off.
2. When it is off, the Braille View and Braille Preview show ASCII characters instead of braille cells.

This changes only how you look at the document. It does not change the document.

**Check:** the Braille View and Braille Preview show cells when **View Braille** is on, and ASCII characters when it is off.

## Open the Braille Preview

**Also called:** embossed view, page view, see the braille pages, preview a BRF

1. Go to **File > Braille Preview** (`Alt+Home`).
2. To move through it, use **Navigate > Go To Page** (`Ctrl+G`). Choose one of three page types:
   - **Print page:** the number at the top right of a braille page.
   - **Braille page:** the number at the bottom right. It includes T-pages and P-pages.
   - **Ordinal page:** the page's place in the whole document.
3. Use the **Find** box to search. Tick **Six Key** to search in six-key input. **Uppercase** appears when a BRF is loaded, because some BRFs use uppercase ASCII and some lowercase.
4. Use the **Next** and **Previous** buttons to move between matches. A search that reaches the end of the document starts again at the beginning.
5. Read the status line for the page, line and cell of the cursor.

**Check:** the page you chose is showing, and the status line gives its page, line and cell.

**Watch out:**

- Pages show in **2 Page View**, with even pages on the left and odd on the right. Turn it off with **View > 2 Page View** for single-sided work.
- A BRF opened in BrailleBlaster appears here and **cannot be edited**. To change the braille, change the source and export again.

## Move around a document

**Also called:** navigate, go to page, jump to a page, find a page

- **Next or previous element:** `Ctrl+Down` or `Ctrl+Up` (**Navigate** menu)
- **Start or end of the document:** `Ctrl+Home` or `Ctrl+End`
- **A page:** `Ctrl+G` (**Navigate > Go To Page**), then pick print, braille or ordinal, type the number and select **Go To**
- **Next or previous page:** `Page Down` or `Page Up`
- **A section of a NIMAS book:** `Alt+End` opens the **Book Tree**
- **A saved place:** **Navigate > Bookmarks** (`Ctrl+Shift+K`). See [Use bookmarks](#use-bookmarks).
- **A word:** `Ctrl+F`, then see [Find and replace](translation-and-editing.md#find-and-replace-text)

An element is one block in the Style View, such as a paragraph, a heading or a whole table. In a document with volumes, **Go To Page** can search within one volume.

## Make the screen comfortable

**Also called:** bigger text, font size, zoom, icon size, toolbar

1. Font size: **View > Increase Font Size** or **Decrease Font Size**, or `Ctrl` with the plus or minus key.
2. Icon size: **View > Icon Size**, then Small, Medium or Large.
3. Toolbar groups: **View > Toolbar**, then tick the groups you want.

**Check:** the text size, icon size and toolbar groups are as you set them.

**Watch out:** every toolbar group is on by default except **View** and **Math**. Turn on **View > Toolbar > Math** before any math work. **Math > Math Help** lists what each math button does.

## Create, open, save, and close files

**Also called:** new document, open a file, save as, recent file, print, quit

- **New document:** **File > New** (`Ctrl+N`)
- **Open:** **File > Open** (`Ctrl+O`). The list below shows the types it accepts.
- **Save:** **File > Save** (`Ctrl+S`)
- **Save a new copy:** **File > Save As** (`Ctrl+Shift+S`)
- **Close the document:** `Ctrl+W`
- **Quit:** `Alt+F4`
- **Reopen a recent file:** **File > Recent Document**
- **Print the Print View to a printer:** **File > Print** (`Ctrl+P`)
- **Emboss:** **File > Emboss** (`Ctrl+E`). See [Emboss a document](output-and-embossing.md#emboss-a-document).

**File > Open** accepts BBX and BBZ, BRF (preview only), BRL, Word (`.docx`), EPUB, HTML and XHTML, Markdown, OpenDocument (`.odt`), LaTeX (`.tex`), plain text, and NIMAS XML or ZIP. See [Open and import](open-and-import.md).

**Watch out:**

- In 3.3 everything you save is a **BBZ**. A BBZ is a zipped NIMAS file set that keeps images with the document. **Save As** makes a new file and leaves the original alone.
- BrailleBlaster 3.3 opens older **BBX** files, including ones from 1.x and 2.0, but no longer saves BBX.
- **File > Print** sends the Print View to a printer. It does not emboss.

## Work with several documents

**Also called:** tabs, more than one file, switch documents

1. Open each file as usual. Up to 10 documents can be open, each on its own tab named for its file.
2. Move between them with `F6` (next) and `Shift+F6` (previous), or **Window > Next Document** and **Previous Document**. Both wrap around. They do nothing with one document open, and they do not work while a dialog such as the Book Tree is open.
3. A new document that has not been saved yet is labelled "New Document." on its tab. Each document is saved on its own. `Ctrl+S` and `Ctrl+Shift+S` act only on the active document. Close one with `Ctrl+W` or the X on its tab.
4. When you quit (`Alt+F4`), BrailleBlaster asks about each unsaved document in turn. **Cancel** stops the quit.

**Check:** each open document has its own tab, and `F6` moves between them.

**Watch out:** a **File > Recent Document** entry for a file that was moved, renamed or deleted gives a **File unavailable** window. Choose **Yes** to remove it from the list or **No** to keep it. A blank new document you have not changed is closed when you open a file.

## Show the Debug menu

**Also called:** hidden menu

**When:** you need the TOC Builder, T-Page Generator, Volume Manager, Alphabetic Reference tools, or **Export to eBraille**.

1. In the Print View, press ``Ctrl+Shift+` `` (the backtick key).
2. Look for **Debug** in the menu bar. Press the same keys again to hide it.

> [!WARNING]
> **Debug menu.** The 3.3 User Guide does not describe these tools. The Training reports they may be unfinished, so proofread everything they make. If the menu is missing or a tool fails, use the by-hand method in [Volumes, TOC, and T-pages](volumes-toc-tpages.md#build-a-toc-by-hand).

**Check:** **Debug** appears in the menu bar. Press the same keys again to hide it.

## Paste text from another program

**Also called:** copy and paste, paste from Word, paste from a web page

1. Copy in the other program and paste with `Ctrl+V`.
2. Text from **another program** arrives as **Body Text** with 3-1 margins, **each line as its own paragraph**. Characters that are not on the keyboard are kept.
3. Text copied from a **BrailleBlaster** document keeps its styles when you paste it into the same document or another open BrailleBlaster document. The paragraph you paste into takes the style of the first paragraph you copied.
4. Apply real styles to anything that needs them. See [Emphasis and styles](emphasis-and-styles.md#apply-a-style).

**Check:** the Style View shows the pasted text as Body Text, with each line as its own paragraph.

**Watch out:** text pasted from another program has no styles beyond Body Text, so a pasted heading or list needs its style applied.

## Use bookmarks

**Also called:** bookmark window, mark a place, saved place

A bookmark is a name you give to a paragraph or other element. Internal links point to bookmarks.

1. Put the cursor in the paragraph to mark.
2. Go to **Navigate > Bookmarks** (`Ctrl+Shift+K`), or open the context menu with `Shift+F10` and choose **Bookmarks**.
3. Type a name. Each name must be different. If the box is empty or the name is used, no bookmark is added.
4. Press `Enter` or select **Add Bookmark at Cursor**.

**To go to a bookmark:** open the Bookmarks window, then double-click it, or select it and press `Enter` or choose **Go To Selected Bookmark**. **Remove Selected Bookmark** deletes one. **Clear Selection** clears the choice in the list.

**Check:** with the cursor in a bookmarked element, the status bar shows **Bookmark ID:** and the name.

**Watch out:** removing a bookmark does not remove the links that point to it. Those links go nowhere until you change or remove them.

**Related:** [Insert, edit, and follow links](interface-and-files.md#insert-edit-and-follow-links)

## Insert, edit, and follow links

**Also called:** hyperlink, web link, URL, email link, cross-reference, internal link

1. Highlight the text to make into a link. It must be in one paragraph and have the same emphasis throughout. With no text selected and the cursor not in a link, nothing happens.
2. Go to **Insert > Insert Link** (`Ctrl+K`), or open the context menu with `Shift+F10` and choose **Insert Link**.
3. For a web address, email address or file: on the **External Links** tab, type the address, then press `Enter` or select **Insert Link**.
4. For a place in the same document: [add a bookmark](#use-bookmarks) first. Then on the **Internal Links** tab, select the bookmark and press `Enter` or select **Set Internal Link**.

**Change or remove a link:** put the cursor in it and press `Ctrl+K`. Type a new address and select **Insert Link**, or pick another bookmark and select **Set Internal Link**. To remove, select **Remove Link** or **Remove Internal Link**. The text stays.

**Follow a link:** hold `Ctrl` and click it. The guide describes no keyboard route for this. Until one is confirmed, copy the address from the link's edit window (`Ctrl+K`) and open it yourself. An external link opens in your browser or the program for that address. An internal link moves the cursor to its bookmark.

**Check:** when the cursor is in a link, the status bar shows its address. On screen, links are blue and underlined in the Print View.

**Watch out:** an internal link points to a bookmark by name. If you later remove the bookmark, the link goes nowhere until you change or remove it.

**Related:** [Use bookmarks](interface-and-files.md#use-bookmarks)

Further reading in the Training course (on GitHub, outside this manual): [Lesson 1, Navigating the BrailleBlaster Interface](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/01-navigating-the-interface.md).

Report a problem with this page: [open a GitHub issue form for this page](https://github.com/mrhunsaker/BrailleBlaster_Manual/issues/new?title=Problem%20on%20page%3A%20Interface%2C%20navigation%2C%20and%20files&body=Page%3A%20interface-and-files.md%0ATask%20or%20section%3A%0ABrailleBlaster%20version%20%28Help%20%3E%20About%29%3A%0AWhat%20I%20expected%3A%0AWhat%20happened%3A%0A%0ADo%20not%20include%20student%20information.). It opens outside this manual. Do not put student information in it.
