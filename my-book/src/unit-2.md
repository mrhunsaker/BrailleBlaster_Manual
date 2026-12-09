# Unit 2 — Advanced lessons

> [!NOTE]
> The lesson sequence below follows the source curriculum. For each task, perform both paths and verify the result before moving on.

## 14 — Importing Markdown and OpenDocument

**Concepts covered:** Markdown and ODT source structure, import behavior, heading/list conversion and inspection.

**Toolbar / pointer procedure**

1. Use **File > Open** and select `.md` or `.odt`
2. Inspect Print and Style Views, headings, lists, emphasis, tables, and special characters
3. correct structural mismatches before output

**Screen-reader / keyboard procedure**

1. `Ctrl+O`
2. use file chooser keyboard navigation
3. Inspect imported elements with `Ctrl+Up` / `Ctrl+Down`

**Completion check**

- Compare the imported document with its source. Check headings, lists, tables, images and captions, equations, footnotes, metadata, reading order, and special characters; record every lost or altered structure before saving.

## 15 — Importing LaTeX, XML, NIMAS and EPUB

**Concepts covered:** Import paths and source-specific structure across LaTeX, XML/DTBook, NIMAS and EPUB.

**Toolbar / pointer procedure**

1. Use **File > Open** for supported source types
2. For NIMAS packages
3. inspect the Book Tree and source hierarchy
4. Compare imported content with the original source
5. verify math, images, metadata, navigation and reading order

**Screen-reader / keyboard procedure**

1. `Ctrl+O`
2. for NIMAS, `Alt+End` opens Book Tree
3. Use arrows to traverse sections and Enter to select
4. Import-specific dialog controls need live label verification

**Completion check**

- Compare the imported document with its source. Check headings, lists, tables, images and captions, equations, footnotes, metadata, reading order, and special characters; record every lost or altered structure before saving.

## 16 — Choosing an import workflow

**Concepts covered:** Source-quality assessment, choosing direct import versus preprocessing, preserving structure and documenting conversion decisions.

**Toolbar / pointer procedure**

1. Inspect the source before opening
2. Choose direct **File > Open** when structure is usable
3. preprocess only when the source requires it
4. After import
5. compare structure and content against the source and record any conversion losses

**Screen-reader / keyboard procedure**

1. `Ctrl+O`
2. navigate source files in the chooser
3. Use element navigation and Style View for structural audit

**Completion check**

- Compare the imported document with its source. Check headings, lists, tables, images and captions, equations, footnotes, metadata, reading order, and special characters; record every lost or altered structure before saving.

## 17 — What Pandoc does for BrailleBlaster

**Concepts covered:** Pandoc's conversion role, intermediate representations, format limits and troubleshooting expectations.

**Toolbar / pointer procedure**

1. Use BrailleBlaster's normal supported import workflow
2. Pandoc generally operates behind the scenes
3. Inspect the converted result and diagnose missing/flattened structures at the source
4. Do not assume installing Pandoc is required for ordinary course use

**Screen-reader / keyboard procedure**

1. Keyboard route follows the relevant File > Open workflow (`Ctrl+O`)
2. Pandoc itself is not a toolbar action in this lesson

**Completion check**

- Verify the selected translation standard and scope, inspect the corrected or translated cells in Braille View, and confirm the exception or correction persists after saving and reopening the working copy.

## 18 — Advanced formatting: boxes, plays, poems and deep lists

**Concepts covered:** Specialized layout structures, container styles, dialogue/character formatting, poetry lineation and nested list depth.

**Toolbar / pointer procedure**

1. Apply the matching loadout and style level to each structural block
2. For containers
3. inspect Breadcrumbs and Style View
4. verify indentation, continuation lines, and boundaries
5. Do not simulate layout with typed spaces

**Screen-reader / keyboard procedure**

1. Use relevant loadouts: Poetry `Ctrl+Shift+P`, Plays `Ctrl+Shift+A`, Lists `Ctrl+Shift+L`
2. levels `Alt+1`–`Alt+8`
3. Use `Ctrl+R` to repeat a style where appropriate

**Completion check**

- Inspect Style View and breadcrumbs to confirm the intended style, hierarchy, nesting, continuation, and block boundaries. Compare the structure with the source and correct any layout simulated with spaces.

## 19 — The eBraille format

**Concepts covered:** eBraille purpose, semantic structure, navigation, export/validation and differences from embossed BRF.

**Toolbar / pointer procedure**

1. Prepare and proofread the structured source first
2. Use the eBraille workflow documented for the installed BrailleBlaster build
3. inspect navigation and semantic structure in the output reader/validator before distribution

**Screen-reader / keyboard procedure**

1. Menu and toolbar names for eBraille export must be checked against the target release
2. do not substitute BRF export
3. Use Tab/arrow navigation in any export dialog and verify selected format

**Completion check**

- Verify the selected translation standard and scope, inspect the corrected or translated cells in Braille View, and confirm the exception or correction persists after saving and reopening the working copy.
