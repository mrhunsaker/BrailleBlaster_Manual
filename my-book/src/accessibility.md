# Accessibility and keyboard use

Every task in this manual can be done from the keyboard. This page explains how, and how to set up a screen reader for braille work. The primary tested target is **Windows 11 with NVDA**. Windows Narrator is not covered. Other screen readers are expected to work the same way, but nothing here has been confirmed for them.

## Reach any menu item by keyboard

When a task says **Styles > Options > Keep With Next**, do this:

1. Press `Alt` plus the menu's letter from the table below. NVDA should announce the menu.
2. Use `Down Arrow` and `Up Arrow` to move through the items. Use `Right Arrow` to open a submenu and `Left Arrow` to close it.
3. Press `Enter` to choose the item.

If a task lists a shortcut, use the shortcut. It is faster and needs no menu.

| Menu | Key | Menu | Key |
| --- | --- | --- | --- |
| File | `Alt+F` | Settings | `Alt+S` |
| Edit | `Alt+E` | Emphasis | `Alt+A` |
| Navigate | `Alt+N` | Styles | `Alt+L` |
| Tools | `Alt+T` | Insert | `Alt+I` |
| View | `Alt+V` | Math | `Alt+M` |
| Help | `Alt+H` | | |

> [!NOTE]
> These are BrailleBlaster's standard menu access keys. They are built into the program and have been confirmed by the manual's maintainer. If you cannot reach a menu with its letter, press `Alt`, then `Left Arrow` or `Right Arrow` to move along the menu bar.

Three shortcuts also work as direct entry points: `Alt+Home` opens the Braille Preview, `Alt+P` toggles the Print View, and `F1` opens the BrailleBlaster User Guide. `Shift+F10` opens the context menu, the same as a right click.

## Work in a dialog

1. When a dialog opens, stop and listen to its title and the first control before you move.
2. `Tab` and `Shift+Tab` move between controls. Arrow keys change radio buttons and lists. `Space` toggles a checkbox. `Enter` presses the default button.
3. Listen to the control's name and its value before you press **OK**.
4. After the dialog closes, check the result in the right view. A dialog closing does not prove the setting changed.

**What NVDA announces.** This manual does not say what NVDA announces when any dialog opens, or in which order its controls are read, because none of this has been confirmed. Each dialog's window title and control names come from the 3.3 User Guide. Listen to the title and the first control, as step 1 says. To help confirm them, see tests C1 to C7 and G1 to G5 in the [Verification status](verification.md#test-before-you-rely-on-it) test list.

## Set up NVDA for braille proofreading

Do this once, and again after a reinstall.

1. Press `NVDA+N` to open the NVDA menu. The NVDA key is usually `Insert`. `Caps Lock` can also be set as the NVDA key.
2. Choose **Preferences > Settings**, then the **Speech** category.
3. Set **Punctuation/symbol level** to **All**.
4. Set speech detail to the highest level that is practical. NVDA spreads detailed reporting over several settings, so turn on the useful ones.
5. Back in BrailleBlaster, test a passage that has punctuation, numbers, symbols and emphasis. Confirm NVDA announces what you need to proofread it.

> [!IMPORTANT]
> Check that punctuation is spoken at **All** before every proofreading session. This setting helps you hear the text. It does not replace checking the real braille in the Braille Preview or a saved BRF.

## Know where you are

- **Braille Preview status line.** In the Braille Preview (`Alt+Home`) the status line shows the page, line and cell of the cursor. The guide says screen readers can read it.
- **Style View and element keys.** `Ctrl+Down` and `Ctrl+Up` move to the next and previous element. The Style View shows each element's style. This is the most reliable way to read styles by ear.
- **Go To Page.** `Ctrl+G` jumps to a print, braille or ordinal page.
- **Book Tree.** `Alt+End` opens the Book Tree for a NIMAS file.
- **Bookmarks.** `Ctrl+Shift+K` opens the Bookmarks window from the **Navigate** menu. When the cursor is in a bookmarked element, the status bar reads "Bookmark ID:" and the name.

## Breadcrumbs can be noisy

When a screen reader is in use and Breadcrumbs are on, every change to the Breadcrumbs is announced. If this gets in the way:

1. Go to **View > Toggle Views** and clear **Breadcrumbs**.
2. Read styles from the Style View and with `Ctrl+Down` and `Ctrl+Up` instead.
3. Turn Breadcrumbs back on when you need the **CONTAINER** button, for example to [remove a container style](emphasis-and-styles.md#remove-a-container-style).

## When a visual cue is the only cue

Several tasks mention colours. Use the matching check below if you cannot see them.

- **"Look at the Breadcrumbs":** Use the Style View and `Ctrl+Down` / `Ctrl+Up`.
- **"Math turns pink":** Check the Braille View for the math indicators. In the ASCII Math Hub, use **Previous Math** and **Next Math** to step through every math element.
- **"Uncontracted text is green, Direct text is purple":** Check the Braille View, or open **Tools > Correct Braille Translation** and use **View Corrections**.
- **"Check the Braille View":** Read it on your braille display, or save a BRF and read that. See [Proofread the saved BRF](proofreading.md#proofread-the-saved-brf).

## Rules for reliable screen-reader work

- Keep focus in BrailleBlaster while a dialog is open. Do not switch to a browser.
- After you choose a menu item, listen for the new dialog's title.
- Six Key Mode is one setting shared by the main window and the Table Editor. Press `Alt+X` once and listen, or check the Print View, before typing ordinary text.
- If a toolbar button has no accessible name, use its menu item instead and report the missing name. See [Verification status](verification.md#report-an-accessibility-problem).
- If a task cannot be finished without a mouse, record exactly what you did, what you expected, and what happened.

## Read this manual with a screen reader

This describes how the manual is built, so you can move through it quickly. The keys given are NVDA's standard browse-mode keys. Other screen readers have their own equivalents.

- **Headings.** Every page has one level-1 heading, its title. Each task is a level-2 heading, and a few have level-3 headings for separate procedures. In NVDA, `H` moves to the next heading, `Shift+H` to the previous, and `1`, `2` and `3` jump to that level.
- **Task lists.** Each chapter starts with a list of its tasks. `L` moves to the next list.
- **Parts of a task.** A task is written in the same order every time. It may start with **Also called** and **When**, then has numbered steps, then **Check** (or **Done when** for a decision), then **Watch out**, then **Related**. These labels are plain text, so a text search for "Watch out" finds them.
- **Finding a task.** Start at [Find a task](find-a-task.md). It lists what you might want to do, and ends with every task in chapter order. For a message on screen, use [Messages and what they mean](messages.md).
- **Tables.** Tables are used only for comparisons, such as shortcuts, margins and format mappings, and each has a header row. Sentences are in lists, not tables. In NVDA, `T` moves to the next table and `Ctrl+Alt` with the arrow keys moves between cells.
- **Links.** Link text says where the link goes. Links to the Training course go to GitHub and leave this manual, and the line that holds them says so. `K` moves to the next link, and `NVDA+F7` lists them.
- **Search.** The site's search opens with `S` or `/`. Browse mode can take those keys, so if search does not open, use Find a task instead.

## How keys are written

- `Ctrl+Shift+B` means hold `Ctrl` and `Shift`, press `B`, then release them.
- A menu path such as **Styles > Options > Keep With Next** is reached with the menu key and the arrow keys. See [Reach any menu item by keyboard](#reach-any-menu-item-by-keyboard).
- A shortcut in brackets after a menu path, as in **File > Open** (`Ctrl+O`), does the same thing faster.
- Your screen reader may read the `+` in a shortcut as "plus", or skip it. The keys are the same either way.
- Commands and file names are shown in code blocks. With punctuation set to **All**, a backslash, a tilde or a percent sign is spoken, so you can read a command exactly.
- Where a step says "select" it means choose by mouse or keyboard. "Context menu" means `Shift+F10`.

## Other formats of this manual

- **One page.** The built site includes `print.html`, the whole manual on one page. It is the easiest way to search it with your screen reader's own find command.
- **Plain text.** `python3 scripts/make_text_edition.py` builds one text file in book order, with one paragraph per line. BrailleBlaster opens plain text, so you can open the file there and save a BRF. Proofread the result. It is a reading copy and not a full transcription.
- **Markdown.** The build also writes each chapter as a Markdown file.
- **PDF.** The build writes a PDF. Its text and integrity are checked, but whether it is a tagged, accessible PDF has not been confirmed. Check it with a PDF accessibility checker before you rely on it.

Further reading: the Training course (on GitHub, outside this manual) has a 15-task test protocol for checking your own setup in [Lesson 51, An Accessible Workflow: Screen Readers, Braille Displays, and the Keyboard](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/51-accessible-workflow.md).

Report a problem with this page: [open a GitHub issue form for this page](https://github.com/mrhunsaker/BrailleBlaster_Manual/issues/new?title=Problem%20on%20page%3A%20Accessibility%20and%20keyboard%20use&body=Page%3A%20accessibility.md%0ATask%20or%20section%3A%0ABrailleBlaster%20version%20%28Help%20%3E%20About%29%3A%0AWhat%20I%20expected%3A%0AWhat%20happened%3A%0A%0ADo%20not%20include%20student%20information.). It opens outside this manual. Do not put student information in it.
