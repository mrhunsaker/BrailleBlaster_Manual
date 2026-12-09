# Unit 1 — Universal lessons

> [!NOTE]
> The lesson sequence below follows the source curriculum. For each task, perform both paths and verify the result before moving on.

## 01 — Navigating the interface

**Concepts covered:** Print, Braille, and Style views; Toggle Views; simulated braille versus ASCII; Braille Preview; page and element navigation; toolbar visibility and sizing; BBZ, BBX, BRF, and PEF.

**Toolbar / pointer procedure**

Show/hide/rearrange views: **View > Toggle Views**; enable a view with its checkbox, then **Rearrange Views** and Move Up/Move Down. Braille Preview: **File > Braille Preview** (`Alt+Home`). Go To Page: **Navigate > Go To Page** (`Ctrl+G`). Previous/Next Element: **Navigate** or `Ctrl+Up` / `Ctrl+Down`. Toolbar groups: **View > Toolbar**. Font size: **View > Increase Font Size / Decrease Font Size**.

**Screen-reader / keyboard procedure**

Use `Alt` and the announced menu mnemonic for View or File; use arrows and Enter if no mnemonic is announced. `Alt+Home` opens Braille Preview; `Ctrl+G` opens Go To Page; `Ctrl+Up` / `Ctrl+Down` moves by element. Confirm view changes by listening for view labels and checking the Braille Preview status line.

> [!IMPORTANT]
> **Completion check:** Confirm the result in the view named by the task, save the editable document, and compare against the source where applicable.

## 02 — Opening and converting Word documents

**Concepts covered:** DOCX import versus completed transcription; source structure; imported headings, lists, emphasis, tables; missing title-style metadata and standalone picture/caption checks.

**Toolbar / pointer procedure**

**File > Open** (or `Ctrl+O`), choose the DOCX in the file chooser, activate Open, then inspect Print View and Style View. Correct structure using the style tools rather than inserting spaces. Compare the imported document with the original, specifically title, standalone images/captions, tables, equations, footnotes, and page breaks.

**Screen-reader / keyboard procedure**

`Ctrl+O`; navigate the file chooser with Tab, arrows, and Enter. After import, use `Ctrl+Up` / `Ctrl+Down` to inspect elements and listen to Style View. No direct import mnemonic is assumed; use Alt-menu navigation and the announced File mnemonic.

> [!IMPORTANT]
> **Completion check:** Confirm the result in the view named by the task, save the editable document, and compare against the source where applicable.

## 03 — Typeface emphasis

**Concepts covered:** Bold, italic, underline, script, transcriber-defined typeforms, removal of emphasis, scope of selection.

**Toolbar / pointer procedure**

Select the exact text in Print View. Use the corresponding toolbar emphasis button if present, or **Format/Styles emphasis controls** as named in the installed build. Verify the emphasis in Braille View. Remove section emphasis with the documented command.

**Screen-reader / keyboard procedure**

Direct shortcuts: `Ctrl+B`, `Ctrl+I`, `Ctrl+U`; Script `Alt+Shift+S`; typeforms 1–5 `Shift+Alt+1` through `Shift+Alt+5`; remove section emphasis `Ctrl+Shift+R`. Confirm selection boundaries before applying.

> [!IMPORTANT]
> **Completion check:** Confirm the result in the view named by the task, save the editable document, and compare against the source where applicable.

## 04 — Applying layout styles

**Concepts covered:** Style hierarchy, layout styles, loadouts, breadcrumbs, container styles, style levels and repeat-style operation.

**Toolbar / pointer procedure**

Place the cursor in the target block or select the intended text. Choose the correct style loadout and style level; inspect the Style View and Breadcrumbs. Configure levels through **Styles > Configure > Style Levels**. To remove a container, use the CONTAINER breadcrumb to select its contents, then apply Body Text.

**Screen-reader / keyboard procedure**

Loadout: `Ctrl+Shift` plus the documented letter; style level: `Alt+1` through `Alt+8`. `Ctrl+R` repeats the last style. Breadcrumb visibility: **View > Toggle Views > Breadcrumbs**. Verify style announcements and resulting hierarchy.

> [!IMPORTANT]
> **Completion check:** Confirm the result in the view named by the task, save the editable document, and compare against the source where applicable.

## 05 — Applying heading levels

**Concepts covered:** Heading hierarchy, heading level selection, navigation structure, consistency and heading verification.

**Toolbar / pointer procedure**

Place cursor in heading paragraph; select the appropriate heading style/level from the Heading loadout or style controls. Check Style View and navigate between headings to confirm hierarchy.

**Screen-reader / keyboard procedure**

Select Heading loadout with `Ctrl+Shift+H`, then the appropriate `Alt+1`–`Alt+8` level. If uncertain which level maps to the required print heading, inspect Style View before proceeding.

> [!IMPORTANT]
> **Completion check:** Confirm the result in the view named by the task, save the editable document, and compare against the source where applicable.

## 06 — Applying list formatting

**Concepts covered:** List structure, list levels, nested lists, continuation and list consistency.

**Toolbar / pointer procedure**

Place cursor in each list paragraph; apply the correct list level using the Lists loadout. Check indentation and Style View; confirm each item belongs to the intended list and nested level.

**Screen-reader / keyboard procedure**

Select Lists loadout with `Ctrl+Shift+L`; apply level using `Alt+1`–`Alt+8`. Navigate element-by-element with `Ctrl+Down` to verify each item.

> [!IMPORTANT]
> **Completion check:** Confirm the result in the view named by the task, save the editable document, and compare against the source where applicable.

## 07 — Math translation toggle

**Concepts covered:** Math versus literary context; Math Translation; Nemeth Block and Inline; translation settings and Math toolbar.

**Toolbar / pointer procedure**

Enable Math toolbar using **View > Toolbar > Math**. Select or position within the math passage, then use **Math > Nemeth Block** or **Math > Nemeth Inline** as appropriate. Verify pink math highlighting and Braille View translation.

**Screen-reader / keyboard procedure**

`Ctrl+M` toggles Math Translation. For menu operations, use Alt-menu navigation to Math, then arrows and Enter. Confirm the selected region and code before translating.

> [!IMPORTANT]
> **Completion check:** Confirm the result in the view named by the task, save the editable document, and compare against the source where applicable.

## 08 — Complex equations and ASCII Math Hub

**Concepts covered:** ASCII Math Hub, entering equations, symbol spacing, equation parsing and checking translated output.

**Toolbar / pointer procedure**

Open **Math > ASCII Math Hub**. Enter the expression using the Hub's documented syntax, review its parsed representation, apply/insert it, then inspect Braille View. Spaces separate symbols in the 3.3 behavior; test the output rather than relying on visual appearance.

**Screen-reader / keyboard procedure**

Alt-menu navigation to Math, arrows to ASCII Math Hub, Enter. Use Tab to move among fields and buttons; screen-reader users should verify each field label and parsed result. No unverified letter mnemonic is supplied.

> [!IMPORTANT]
> **Completion check:** Confirm the result in the view named by the task, save the editable document, and compare against the source where applicable.

## 09 — Spatial Math Editor

**Concepts covered:** Spatial math construction, layout, expression components and output verification.

**Toolbar / pointer procedure**

Open **Math > Spatial Math Editor**. Follow the editor's labelled controls to build the expression, verify row/column relationships, apply the result, and inspect the resulting braille layout in Braille View/Preview.

**Screen-reader / keyboard procedure**

Alt-menu navigation to Math > Spatial Math Editor; use Tab/Shift+Tab and arrow keys within labelled controls. Exact toolbar buttons and editor-specific accelerators require verification in the installed build.

> [!IMPORTANT]
> **Completion check:** Confirm the result in the view named by the task, save the editable document, and compare against the source where applicable.

## 10 — Spatial number lines

**Concepts covered:** Number-line layout, intervals, labels, direction, endpoints and tactile/print meaning.

**Toolbar / pointer procedure**

Use the number-line workflow in the Spatial Math Editor. Enter start/end values, interval and labels; review direction and spacing; insert the generated structure and proofread the print and braille representations.

**Screen-reader / keyboard procedure**

Open the Spatial Math Editor via Math menu. Navigate labelled fields with Tab and set values with keyboard input. Verify every endpoint and interval in the dialog before applying.

> [!IMPORTANT]
> **Completion check:** Confirm the result in the view named by the task, save the editable document, and compare against the source where applicable.

## 11 — Contraction Relaxer

**Concepts covered:** Contraction relaxation, translation exceptions, uncontracted braille standard prerequisite and Change Translation.

**Toolbar / pointer procedure**

Set **Settings > Translation Settings > Braille Standard** to an uncontracted standard supported by the Relaxer. Open **Settings > Translation Settings > Contraction Relaxer**, configure the desired exception, apply it, and verify Braille View. Use **Tools > Change Translation** for selected text when appropriate.

**Screen-reader / keyboard procedure**

`Ctrl+Shift+T` applies Change Translation: Uncontracted to selected text; `Ctrl+D` applies Direct. The Relaxer itself has no shortcut. Use Alt-menu navigation to Settings, then arrows through Translation Settings.

> [!IMPORTANT]
> **Completion check:** Confirm the result in the view named by the task, save the editable document, and compare against the source where applicable.

## 12 — Global Find and Replace with formatting

**Concepts covered:** Find/replace scope, repeated matches, formatting-aware replacement, safe replacement and verification.

**Toolbar / pointer procedure**

Open **Edit > Find and Replace** (`Ctrl+F`). Enter the search text, specify replacement and any formatting options, inspect scope/options, then replace one occurrence first. Verify before using Replace All; use Find Next to inspect remaining matches.

**Screen-reader / keyboard procedure**

`Ctrl+F`; `F3` next match; `Shift+F3` previous match. Use Tab to move through labelled search/replacement controls; read options before activating Replace All.

> [!IMPORTANT]
> **Completion check:** Confirm the result in the view named by the task, save the editable document, and compare against the source where applicable.

## 13 — Paper size and connecting an embosser

**Concepts covered:** Page properties, paper size, embosser configuration, BRF/PEF export and test output.

**Toolbar / pointer procedure**

Set **Settings > Page Properties**; configure **Settings > Embosser Settings** for the connected device. Save, then **File > Export > Save BRF/PEF**. Verify the exported file and perform a controlled test emboss only when the device and paper are ready.

**Screen-reader / keyboard procedure**

Alt-menu navigation to Settings and File > Export. `Ctrl+E` Emboss; `Ctrl+P` Print View to printer. Export dialog keyboard route: Tab through format, destination, and action; confirm format and path before activation.

> [!IMPORTANT]
> **Completion check:** Confirm the result in the view named by the task, save the editable document, and compare against the source where applicable.
