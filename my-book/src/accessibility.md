# Accessibility and navigation conventions


## Primary environment: Windows 11 with NVDA

This guide's primary screen-reader workflow is **Windows 11 + NVDA**. Keep NVDA running while following the procedures. Use its speech output to confirm each control's name, role, state, and available actions. The NVDA key is usually `Insert`; `Caps Lock` can also be configured as the NVDA key.

### NVDA settings for brailling work

For braille production and proofreading, configure NVDA to speak punctuation
and as much useful detail as the installed version allows.

1. Press `NVDA+N` to open the NVDA menu.
2. Choose **Preferences > Settings**.
3. Open the **Speech** category.
4. Set **Punctuation/symbol level** to **All**.
5. Set speech detail/verbosity to the highest practical level available in
   your NVDA version and in the current application. NVDA may expose detailed
   reporting through several settings rather than one universal verbosity
   control; enable the useful reporting options available to you.
6. Return to BrailleBlaster and test a passage containing punctuation,
   numbers, symbols, and emphasis. Confirm that NVDA announces the details
   needed to proofread the passage.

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

### Windows 11 + NVDA keyboard route

1. Use a documented BrailleBlaster shortcut when one is listed for the task.
2. If no direct shortcut applies, press `Alt` to move focus to the menu bar and listen for NVDA to announce the active menu.
3. Press a menu mnemonic only when NVDA announces it for that menu in the installed build. Do not infer a mnemonic from the menu name.
4. If no mnemonic is announced, use `Left Arrow` / `Right Arrow` to select a menu, `Down Arrow` to open it, and `Up Arrow` / `Down Arrow` to move through items. Press `Enter` to activate.
5. In dialogs, use `Tab` / `Shift+Tab` to move between controls, arrow keys for radio buttons and lists, `Space` to toggle checkboxes, and `Enter` to activate the default button. Listen for the control label and selected value before confirming.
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