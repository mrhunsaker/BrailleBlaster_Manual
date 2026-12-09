# Accessibility and navigation conventions


## Primary environment: Windows 11 with NVDA

This guide's primary screen-reader workflow is **Windows 11 + NVDA**. Instructions
should be followed with NVDA running, and the NVDA speech output should be used
to confirm the name, role, state, and available actions of each control.

### NVDA settings for brailling work

For proofreading and preparing braille, use a deliberately detailed speech
configuration:

- Set **Punctuation/symbol level** to **All**. This makes punctuation and
  symbols more likely to be announced instead of being skipped or spoken only
  selectively.
- Set ** verbosity** to the highest practical level available in the NVDA
  configuration and the current application/control. Prefer detailed
  announcements over terse speech while learning, editing, and proofreading.
- If a control or document area has its own speech or verbosity behavior,
  verify the actual output in that context; a global setting does not guarantee
  identical announcements in every application.

In NVDA, open the NVDA menu with **NVDA+N**, choose **Preferences**, then
**Settings**. Locate the speech/punctuation options in the Speech category.
NVDA versions may label or organize individual options differently, so use
the setting names announced by the installed version rather than relying on
an assumed dialog tab order.

> [!IMPORTANT]
> **Braille-production rule:** Before proofreading a braille-ready document,
> confirm that punctuation is being spoken at the **All** level and that speech
> verbosity is set as high as is practical. This is a recommended working
> configuration, not a substitute for checking the actual braille output and
> the document's transcription settings.

### Scope of screen-reader support

NVDA is the primary screen reader covered by this guide. Windows Narrator is
not used as the default instructional path. Its interaction model and
announcements can differ, so Narrator-specific behavior should not be inferred
from the NVDA steps. If a later edition adds Narrator coverage, it should be a
separately tested alternative rather than a replacement for the NVDA workflow.


## Two equivalent routes

Every task should be taught using both routes below. If the application exposes a named toolbar button, identify it by its accessible name and toolbar group. Do not identify a button by color, position alone, or an unverified icon.

### Pointer / toolbar route

1. Start in the named BrailleBlaster view (usually **Print View** for document editing).
2. Locate the named toolbar group and button. If the button is not visible, use **View > Toolbar** to show the group.
3. Activate the button and complete the dialog in the order described in the relevant task.
4. Confirm the result in the appropriate view: Print, Braille, Style, or Braille Preview.
5. Save the editable source document before exporting final output.

### Screen-reader / keyboard route

1. Use a documented direct shortcut when one exists.
2. Otherwise press `Alt` to move focus to the menu bar. Use the screen reader's menu announcement to identify the active menu.
3. If the menu exposes an announced mnemonic, press that letter. Do not assume that a letter mnemonic is identical on Windows, macOS, Linux, or across releases.
4. If no mnemonic is announced, use `Left Arrow` / `Right Arrow` to select the menu, `Down Arrow` to open it, and `Up Arrow` / `Down Arrow` to move through items. Press `Enter` to activate.
5. In dialogs, use `Tab` / `Shift+Tab` to move between controls, arrow keys for radio buttons and lists, `Space` to toggle checkboxes, and `Enter` to activate the default button. Confirm the screen reader announces the control label and selected value.
6. Verify the result in the corresponding view. A dialog closing is not proof that the intended setting changed.

**Mnemonic convention:** In this guide, `Alt`, then a letter, then arrows means: open the menu bar, use the *announced mnemonic* if available, then navigate the menu. A literal letter is supplied only when verified for the target build. Never infer a mnemonic from the first letter of a menu label.

> [!TIP]
> When a dialog opens, pause and listen to its title and the first control announcement before navigating. This helps establish the dialog's focus context and reduces the risk of changing the wrong setting.

## Document views

- **Print View** is the editing surface for document text.
- **Braille View** displays the translation.
- **Style View** exposes structural styles.
- **Braille Preview** shows page-formatted output and is read-only for BRF files.

The views are representations of one document, not separate documents. Check more than one view after structural or translation changes.

## Confirmed shortcuts from the source curriculum

| Shortcut | Action |
|---|---|
| `Ctrl+N` / `Ctrl+O` | New / Open |
| `Ctrl+S` / `Ctrl+Shift+S` | Save / Save As |
| `Ctrl+Z` / `Ctrl+Y` | Undo / Redo |
| `Ctrl+X` / `Ctrl+C` / `Ctrl+V` | Cut / Copy / Paste |
| `Ctrl+F` | Find and Replace |
| `F3` / `Shift+F3` | Next / previous search result |
| `F7` | Spell check |
| `Ctrl+Home` / `Ctrl+End` | Start / end of document |
| `Ctrl+Up` / `Ctrl+Down` | Previous / next element |
| `Ctrl+G` | Go To Page |
| `Alt+Home` | Braille Preview |
| `Alt+P` | Toggle Print View |
| `Ctrl+B` / `Ctrl+I` / `Ctrl+U` | Bold / Italic / Underline |
| `Ctrl+M` | Toggle Math Translation |
| `Ctrl+Shift+T` | Change Translation: Uncontracted |
| `Ctrl+D` | Change Translation: Direct |
| `Ctrl+T` | Correct Braille Translation |
| `Alt+X` | Six Key Mode (Print View and Table Editor) |
| `Ctrl+Enter` / `Shift+Enter` | Page break / line break |
| `Ctrl+5` | Convert selected text to print page number |
| `Ctrl+Space` | Non-breaking space |
| `Ctrl+R` | Repeat last style |
| `F2` / `Ctrl+F2` / `Ctrl+Shift+F2` | Insert line number / Wrap Prose / Edit line number |
| `Ctrl+W` / `Alt+F4` | Close document / quit |
| `Ctrl+E` / `Ctrl+P` | Emboss / Print View to printer |

## Style loadouts

Choose a loadout with `Ctrl+Shift` plus its letter, then apply a level with `Alt+1` through `Alt+8`.

| Loadout | Shortcut |
|---|---|
| Basic | `Ctrl+Shift+B` |
| Heading | `Ctrl+Shift+H` |
| Lists | `Ctrl+Shift+L` |
| Poetry | `Ctrl+Shift+P` |
| Plays | `Ctrl+Shift+A` |
| Glossary | `Ctrl+Shift+G` |
| Index | `Ctrl+Shift+I` |
| Exercise Material | `Ctrl+Shift+E` |
| Caption | `Ctrl+Shift+C` |
| Notes | `Ctrl+Shift+N` |
| Numeric | `Ctrl+Shift+U` |
| Miscellaneous | `Ctrl+Shift+0` |

## Screen-reader operating rules

- Keep focus in the application; avoid switching to a browser or help page while a modal dialog is open.
- Read the dialog title and each control label before changing values.
- After activating a menu item, listen for the new window or dialog title.
- When a toolbar button has no accessible name, record it as an accessibility defect; do not teach it as a reliable control.
- Use the Braille Preview status line (page, line, cell) to confirm reading position.
- If an action cannot be completed without a mouse, document the limitation and provide an alternate route or report it for remediation.