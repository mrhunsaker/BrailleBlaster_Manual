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
> These letters come from the program's source, through the Training course. They have not been confirmed on every build. If NVDA announces a different letter for a menu, use the one it announces. If a menu has no announced letter, press `Alt`, then `Left Arrow` or `Right Arrow` to reach it.

Three shortcuts also work as direct entry points: `Alt+Home` opens the Braille Preview, `Alt+P` toggles the Print View, and `F1` opens the BrailleBlaster User Guide. `Shift+F10` opens the context menu, the same as a right click.

## Work in a dialog

1. When a dialog opens, stop and listen to its title and the first control before you move.
2. `Tab` and `Shift+Tab` move between controls. Arrow keys change radio buttons and lists. `Space` toggles a checkbox. `Enter` presses the default button.
3. Listen to the control's name and its value before you press **OK**.
4. After the dialog closes, check the result in the right view. A dialog closing does not prove the setting changed.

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
- **Bookmarks.** The **Navigate** menu has bookmarks from version 3.2.

## Breadcrumbs can be noisy

When a screen reader is in use and Breadcrumbs are on, every change to the Breadcrumbs is announced. If this gets in the way:

1. Go to **View > Toggle Views** and clear **Breadcrumbs**.
2. Read styles from the Style View and with `Ctrl+Down` and `Ctrl+Up` instead.
3. Turn Breadcrumbs back on when you need the **CONTAINER** button, for example to [remove a container style](emphasis-and-styles.md#remove-a-container-style).

## When a visual cue is the only cue

Several tasks mention colours. Use the matching check below if you cannot see them.

| The manual says | If you cannot use it |
| --- | --- |
| "Look at the Breadcrumbs" | Use the Style View and `Ctrl+Down` / `Ctrl+Up`. |
| "Math turns pink" | Check the Braille View for the math indicators. In the ASCII Math Hub, use **Previous Math** and **Next Math** to step through every math element. |
| "Uncontracted text is green, Direct text is purple" | Check the Braille View, or open **Tools > Correct Braille Translation** and use **View Corrections**. |
| "Check the Braille View" | Read it on your braille display, or save a BRF and read that. See [Proofreading](proofreading.md#proofread-the-saved-brf). |

## Rules for reliable screen-reader work

- Keep focus in BrailleBlaster while a dialog is open. Do not switch to a browser.
- After you choose a menu item, listen for the new dialog's title.
- Six Key Mode is one setting shared by the main window and the Table Editor. Press `Alt+X` once and listen, or check the Print View, before typing ordinary text.
- If a toolbar button has no accessible name, use its menu item instead and report the missing name. See [Verification status](verification.md#report-an-accessibility-problem).
- If a task cannot be finished without a mouse, record exactly what you did, what you expected, and what happened.

Further reading: [Training Lesson 51](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/51-accessible-workflow.md) has a 15-task test protocol for checking your own setup.
