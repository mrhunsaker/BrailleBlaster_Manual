# Unit 2 — Advanced lessons

> [!NOTE]
> The lesson sequence below follows the source curriculum. For each task, perform both paths and verify the result before moving on.

## 14 — Importing Markdown and OpenDocument

**Concepts covered:** Markdown and ODT source structure, import behavior, heading/list conversion and inspection.

**Toolbar / pointer procedure**

Use **File > Open** and select `.md` or `.odt`. Inspect Print and Style Views, headings, lists, emphasis, tables, and special characters; correct structural mismatches before output.

**Screen-reader / keyboard procedure**

`Ctrl+O`; use file chooser keyboard navigation. Inspect imported elements with `Ctrl+Up` / `Ctrl+Down`.

> [!IMPORTANT]
> **Completion check:** Confirm the result in the view named by the task, save the editable document, and compare against the source where applicable.

## 15 — Importing LaTeX, XML, NIMAS and EPUB

**Concepts covered:** Import paths and source-specific structure across LaTeX, XML/DTBook, NIMAS and EPUB.

**Toolbar / pointer procedure**

Use **File > Open** for supported source types. For NIMAS packages, inspect the Book Tree and source hierarchy. Compare imported content with the original source; verify math, images, metadata, navigation and reading order.

**Screen-reader / keyboard procedure**

`Ctrl+O`; for NIMAS, `Alt+End` opens Book Tree. Use arrows to traverse sections and Enter to select. Import-specific dialog controls need live label verification.

> [!IMPORTANT]
> **Completion check:** Confirm the result in the view named by the task, save the editable document, and compare against the source where applicable.

## 16 — Choosing an import workflow

**Concepts covered:** Source-quality assessment, choosing direct import versus preprocessing, preserving structure and documenting conversion decisions.

**Toolbar / pointer procedure**

Inspect the source before opening. Choose direct **File > Open** when structure is usable; preprocess only when the source requires it. After import, compare structure and content against the source and record any conversion losses.

**Screen-reader / keyboard procedure**

`Ctrl+O`; navigate source files in the chooser. Use element navigation and Style View for structural audit.

> [!IMPORTANT]
> **Completion check:** Confirm the result in the view named by the task, save the editable document, and compare against the source where applicable.

## 17 — What Pandoc does for BrailleBlaster

**Concepts covered:** Pandoc's conversion role, intermediate representations, format limits and troubleshooting expectations.

**Toolbar / pointer procedure**

Use BrailleBlaster's normal supported import workflow; Pandoc generally operates behind the scenes. Inspect the converted result and diagnose missing/flattened structures at the source. Do not assume installing Pandoc is required for ordinary course use.

**Screen-reader / keyboard procedure**

Keyboard route follows the relevant File > Open workflow (`Ctrl+O`). Pandoc itself is not a toolbar action in this lesson.

> [!IMPORTANT]
> **Completion check:** Confirm the result in the view named by the task, save the editable document, and compare against the source where applicable.

## 18 — Advanced formatting: boxes, plays, poems and deep lists

**Concepts covered:** Specialized layout structures, container styles, dialogue/character formatting, poetry lineation and nested list depth.

**Toolbar / pointer procedure**

Apply the matching loadout and style level to each structural block. For containers, inspect Breadcrumbs and Style View; verify indentation, continuation lines, and boundaries. Do not simulate layout with typed spaces.

**Screen-reader / keyboard procedure**

Use relevant loadouts: Poetry `Ctrl+Shift+P`, Plays `Ctrl+Shift+A`, Lists `Ctrl+Shift+L`; levels `Alt+1`–`Alt+8`. Use `Ctrl+R` to repeat a style where appropriate.

> [!IMPORTANT]
> **Completion check:** Confirm the result in the view named by the task, save the editable document, and compare against the source where applicable.

## 19 — The eBraille format

**Concepts covered:** eBraille purpose, semantic structure, navigation, export/validation and differences from embossed BRF.

**Toolbar / pointer procedure**

Prepare and proofread the structured source first. Use the eBraille workflow documented for the installed BrailleBlaster build; inspect navigation and semantic structure in the output reader/validator before distribution.

**Screen-reader / keyboard procedure**

Menu and toolbar names for eBraille export must be checked against the target release; do not substitute BRF export. Use Tab/arrow navigation in any export dialog and verify selected format.

> [!IMPORTANT]
> **Completion check:** Confirm the result in the view named by the task, save the editable document, and compare against the source where applicable.
