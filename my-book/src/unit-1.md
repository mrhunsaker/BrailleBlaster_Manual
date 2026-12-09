# Unit 1 — Universal lessons

> [!NOTE]
> The lesson sequence below follows the source curriculum. For each task, perform both paths and verify the result before moving on.

## 01 — Navigating the interface

**Concepts covered:** Print, Braille, and Style views; Toggle Views; simulated braille versus ASCII; Braille Preview; page and element navigation; toolbar visibility and sizing; BBZ, BBX, BRF, and PEF.

**Toolbar / pointer procedure**

1. Show/hide/rearrange views: **View > Toggle Views**
2. enable a view with its checkbox, then **Rearrange Views** and Move Up/Move Down
3. Braille Preview: **File > Braille Preview** (`Alt+Home`)
4. Go To Page: **Navigate > Go To Page** (`Ctrl+G`)
5. Previous/Next Element: **Navigate** or `Ctrl+Up` / `Ctrl+Down`
6. Toolbar groups: **View > Toolbar**
7. Font size: **View > Increase Font Size / Decrease Font Size**

**Screen-reader / keyboard procedure**

1. Use `Alt` and the announced menu mnemonic for View or File
2. use arrows and Enter if no mnemonic is announced
3. `Alt+Home` opens Braille Preview
4. `Ctrl+G` opens Go To Page
5. `Ctrl+Up` / `Ctrl+Down` moves by element
6. Confirm view changes by listening for view labels and checking the Braille Preview status line

**Completion check**

- Navigate among Print, Braille, and Style views; confirm each view is announced, verify Braille Preview opens read-only output, move to a known page and adjacent elements, then save and reopen the document without losing the selected view configuration.

## 02 — Opening and converting Word documents

**Concepts covered:** DOCX import versus completed transcription; source structure; imported headings, lists, emphasis, tables; missing title-style metadata and standalone picture/caption checks.

**Toolbar / pointer procedure**

1. **File > Open** (or `Ctrl+O`)
2. choose the DOCX in the file chooser
3. activate Open
4. then inspect Print View and Style View
5. Correct structure using the style tools rather than inserting spaces
6. Compare the imported document with the original, specifically title, standalone images/captions, tables, equations, footnotes, and page breaks

**Screen-reader / keyboard procedure**

1. `Ctrl+O`
2. navigate the file chooser with Tab, arrows, and Enter
3. After import
4. use `Ctrl+Up` / `Ctrl+Down` to inspect elements and listen to Style View
5. No direct import mnemonic is assumed
6. use Alt-menu navigation and the announced File mnemonic

**Completion check**

- Compare the imported DOCX with the original file and account for every heading, list level, emphasis span, table, image/caption, equation, footnote, page break, and metadata field; repair structural losses and record any conversion that cannot be preserved.

## 03 — Typeface emphasis

**Concepts covered:** Bold, italic, underline, script, transcriber-defined typeforms, removal of emphasis, scope of selection.

**Toolbar / pointer procedure**

1. Select the exact text in Print View
2. Use the corresponding toolbar emphasis button if present, or **Format/Styles emphasis controls** as named in the installed build
3. Verify the emphasis in Braille View
4. Remove section emphasis with the documented command

**Screen-reader / keyboard procedure**

1. Direct shortcuts: `Ctrl+B`, `Ctrl+I`, `Ctrl+U`
2. Script `Alt+Shift+S`
3. typeforms 1–5 `Shift+Alt+1` through `Shift+Alt+5`
4. remove section emphasis `Ctrl+Shift+R`
5. Confirm selection boundaries before applying

**Completion check**

- Apply bold, italic, underline, script, and any required transcriber-defined typeform to controlled sample text; verify the exact boundaries in Braille View and confirm neighboring text remains unchanged after save/reopen.

## 04 — Applying layout styles

**Concepts covered:** Style hierarchy, layout styles, loadouts, breadcrumbs, container styles, style levels and repeat-style operation.

**Toolbar / pointer procedure**

1. Place the cursor in the target block or select the intended text
2. Choose the correct style loadout and style level
3. inspect the Style View and Breadcrumbs
4. Configure levels through **Styles > Configure > Style Levels**
5. To remove a container
6. use the CONTAINER breadcrumb to select its contents
7. then apply Body Text

**Screen-reader / keyboard procedure**

1. Loadout: `Ctrl+Shift` plus the documented letter
2. style level: `Alt+1` through `Alt+8`
3. `Ctrl+R` repeats the last style
4. Breadcrumb visibility: **View > Toggle Views > Breadcrumbs**
5. Verify style announcements and resulting hierarchy

**Completion check**

- Apply a paragraph/container style from the intended loadout, inspect Style View and breadcrumbs, verify nesting and continuation, then remove the container on a test copy and confirm only the intended block returns to Body Text.

## 05 — Applying heading levels

**Concepts covered:** Heading hierarchy, heading level selection, navigation structure, consistency and heading verification.

**Toolbar / pointer procedure**

1. Place cursor in heading paragraph
2. select the appropriate heading style/level from the Heading loadout or style controls
3. Check Style View and navigate between headings to confirm hierarchy

**Screen-reader / keyboard procedure**

1. Select Heading loadout with `Ctrl+Shift+H`, then the appropriate `Alt+1`–`Alt+8` level
2. If uncertain which level maps to the required print heading
3. inspect Style View before proceeding

**Completion check**

- Apply at least two heading levels to a sample outline; verify the hierarchy in Style View and heading navigation, confirm no level is skipped, and compare heading text and sequence with the source.

## 06 — Applying list formatting

**Concepts covered:** List structure, list levels, nested lists, continuation and list consistency.

**Toolbar / pointer procedure**

1. Place cursor in each list paragraph
2. apply the correct list level using the Lists loadout
3. Check indentation and Style View
4. confirm each item belongs to the intended list and nested level

**Screen-reader / keyboard procedure**

1. Select Lists loadout with `Ctrl+Shift+L`
2. apply level using `Alt+1`–`Alt+8`
3. Navigate element-by-element with `Ctrl+Down` to verify each item

**Completion check**

- Format a nested list with at least two levels; verify item membership, continuation paragraphs, sequence, and nesting in Style View and keyboard element navigation, and confirm no list structure was simulated with spaces.

## 07 — Math translation toggle

**Concepts covered:** Math versus literary context; Math Translation; Nemeth Block and Inline; translation settings and Math toolbar.

**Toolbar / pointer procedure**

1. Enable Math toolbar using **View > Toolbar > Math**
2. Select or position within the math passage
3. then use **Math > Nemeth Block** or **Math > Nemeth Inline** as appropriate
4. Verify pink math highlighting and Braille View translation

**Screen-reader / keyboard procedure**

1. `Ctrl+M` toggles Math Translation
2. For menu operations
3. use Alt-menu navigation to Math, then arrows and Enter
4. Confirm the selected region and code before translating

**Completion check**

- Toggle Math Translation on a controlled expression and compare enabled/disabled behavior; verify the intended region only is affected and that the chosen math context and braille code remain correct in surrounding prose.

## 08 — Complex equations and ASCII Math Hub

**Concepts covered:** ASCII Math Hub, entering equations, symbol spacing, equation parsing and checking translated output.

**Toolbar / pointer procedure**

1. Open **Math > ASCII Math Hub**
2. Enter the expression using the Hub's documented syntax
3. review its parsed representation
4. apply/insert it
5. then inspect Braille View
6. Spaces separate symbols in the 3.3 behavior
7. test the output rather than relying on visual appearance

**Screen-reader / keyboard procedure**

1. Alt-menu navigation to Math, arrows to ASCII Math Hub
2. Enter
3. Use Tab to move among fields and buttons
4. screen-reader users should verify each field label and parsed result
5. No unverified letter mnemonic is supplied

**Completion check**

- Enter a representative expression in ASCII Math Hub; verify field labels and parsed structure, check symbol spacing and grouping, insert the expression, and compare its Braille View output with the source expression.

## 09 — Spatial Math Editor

**Concepts covered:** Spatial math construction, layout, expression components and output verification.

**Toolbar / pointer procedure**

1. Open **Math > Spatial Math Editor**
2. Follow the editor's labelled controls to build the expression
3. verify row/column relationships
4. apply the result, and inspect the resulting braille layout in Braille View/Preview

**Screen-reader / keyboard procedure**

1. Alt-menu navigation to Math > Spatial Math Editor
2. use Tab/Shift+Tab and arrow keys within labelled controls
3. Exact toolbar buttons and editor-specific accelerators require verification in the installed build

**Completion check**

- Build a representative spatial expression with the Spatial Math Editor; verify each component and row/column relationship using labelled controls, then compare the inserted print and braille layouts with the source problem.

## 10 — Spatial number lines

**Concepts covered:** Number-line layout, intervals, labels, direction, endpoints and tactile/print meaning.

**Toolbar / pointer procedure**

1. Use the number-line workflow in the Spatial Math Editor
2. Enter start/end values, interval and labels
3. review direction and spacing
4. insert the generated structure and proofread the print and braille representations

**Screen-reader / keyboard procedure**

1. Open the Spatial Math Editor via Math menu
2. Navigate labelled fields with Tab and set values with keyboard input
3. Verify every endpoint and interval in the dialog before applying

**Completion check**

- Create a number line with known endpoints, intervals, direction, and labels; verify each value and position against the source, and inspect both print and braille/tactile representations for omitted or reversed information.

## 11 — Contraction Relaxer

**Concepts covered:** Contraction relaxation, translation exceptions, uncontracted braille standard prerequisite and Change Translation.

**Toolbar / pointer procedure**

1. Set **Settings > Translation Settings > Braille Standard** to an uncontracted standard supported by the Relaxer
2. Open **Settings > Translation Settings > Contraction Relaxer**
3. configure the desired exception
4. apply it, and verify Braille View
5. Use **Tools > Change Translation** for selected text when appropriate

**Screen-reader / keyboard procedure**

1. `Ctrl+Shift+T` applies Change Translation: Uncontracted to selected text
2. `Ctrl+D` applies Direct
3. The Relaxer itself has no shortcut
4. Use Alt-menu navigation to Settings, then arrows through Translation Settings

**Completion check**

- Set the required uncontracted braille standard before opening Contraction Relaxer; apply one controlled exception, confirm the affected word or passage changes as intended, and verify unrelated text remains contracted according to the selected standard.

## 12 — Global Find and Replace with formatting

**Concepts covered:** Find/replace scope, repeated matches, formatting-aware replacement, safe replacement and verification.

**Toolbar / pointer procedure**

1. Open **Edit > Find and Replace** (`Ctrl+F`)
2. Enter the search text, specify replacement and any formatting options
3. inspect scope/options, then replace one occurrence first
4. Verify before using Replace All
5. use Find Next to inspect remaining matches

**Screen-reader / keyboard procedure**

1. `Ctrl+F`
2. `F3` next match
3. `Shift+F3` previous match
4. Use Tab to move through labelled search/replacement controls
5. read options before activating Replace All

**Completion check**

- Run Find and Replace on a controlled sample containing multiple matches and formatting; replace one occurrence first, inspect scope and formatting, then use Replace All only after confirming the result and checking remaining matches.

## 13 — Paper size and connecting an embosser

**Concepts covered:** Page properties, paper size, embosser configuration, BRF/PEF export and test output.

**Toolbar / pointer procedure**

1. Set **Settings > Page Properties**
2. configure **Settings > Embosser Settings** for the connected device
3. Save, then **File > Export > Save BRF/PEF**
4. Verify the exported file and perform a controlled test emboss only when the device and paper are ready

**Screen-reader / keyboard procedure**

1. Alt-menu navigation to Settings and File > Export
2. `Ctrl+E` Emboss
3. `Ctrl+P` Print View to printer
4. Export dialog keyboard route: Tab through format, destination, and action
5. confirm format and path before activation

**Completion check**

- Verify page dimensions, margins, and embosser configuration against the job specification; export the required BRF/PEF format to the intended destination, inspect the file, and compare a controlled test emboss with the specified geometry.
