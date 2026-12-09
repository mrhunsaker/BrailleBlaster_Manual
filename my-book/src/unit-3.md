# Unit 3 — Transcriber-focused lessons

> [!NOTE]
> The lesson sequence below follows the source curriculum. For each task, perform both paths and verify the result before moving on.

## 20 — Importing and working with NIMAS files

**Concepts covered:** NIMAS package contents, Book Tree navigation, metadata, images, structure and textbook workflow.

**Toolbar / pointer procedure**

1. Open the NIMAS XML or ZIP using **File > Open**
2. Open the Book Tree
3. inspect sections/headings
4. navigate to content, and verify images, math, tables and metadata against the source package

**Screen-reader / keyboard procedure**

1. `Ctrl+O`
2. `Alt+End` opens Book Tree
3. Use arrow keys to move through the tree and Enter to open/select the announced node

**Completion check**

- Import a representative NIMAS package and verify package metadata, manifest/resource references, reading order, headings, images, and MathML; compare the resulting document with the source package and log unsupported elements.

## 21 — Running heads and page numbering

**Concepts covered:** Running heads, print/braille page numbering, page-number settings and editing existing numbers.

**Toolbar / pointer procedure**

1. Set **Settings > Page Numbers**
2. Insert a running head using **Insert > Running Head**
3. To correct an existing number use **Edit > Edit Page Number**
4. Verify page sequence and running head in Braille Preview

**Screen-reader / keyboard procedure**

1. `Ctrl+5` converts selected text to a print page number
2. Use Alt-menu navigation for Insert, Settings, and Edit
3. Braille Preview: `Alt+Home`

**Completion check**

- Check running heads and print/braille page-number sequences across several page boundaries; verify placement, continuation, blank-page behavior, and consistency with the job's pagination specification.

## 22 — Transcriber's notes in the text

**Concepts covered:** Transcriber's notes, note boundaries, explanatory content, note style and distinction from source text.

**Toolbar / pointer procedure**

1. Select or place the cursor at the note paragraph and apply the Notes loadout/style
2. Ensure the note is clearly distinguished from the source and uses the appropriate note convention
3. Inspect Style and Braille Views

**Screen-reader / keyboard procedure**

1. Notes loadout `Ctrl+Shift+N`, then appropriate `Alt+1`–`Alt+8` style level
2. Confirm note boundaries by element navigation

**Completion check**

- Insert a transcriber's note around a controlled passage; verify opening/closing boundaries, scope, placement, and braille rendering, then confirm the note does not alter adjacent text or source meaning.

## 23 — TOC tool and distributing a TOC among volumes

**Concepts covered:** TOC Builder, generated contents, volume breaks, volume manager and cross-checking page references.

**Toolbar / pointer procedure**

1. Use the TOC Builder and Volume Manager tools (the curriculum locates these in the Debug menu in 3.x)
2. Generate/update the TOC only after headings and pagination are stable
3. Insert volume breaks as required
4. then compare TOC entries and page references with Braille Preview

**Screen-reader / keyboard procedure**

1. Enable Debug menu if hidden using the documented toggle `Ctrl+Shift+` (backtick)
2. Then use Alt-menu navigation and arrows to TOC Builder or Volume Manager
3. Verify exact menu exposure in target build

**Completion check**

- Generate a table of contents, distribute it across volumes where required, and compare every entry and page reference with final pagination; verify volume sequence and navigation in Braille Preview.

## 24 — T-Page Generator

**Concepts covered:** T-pages, generated preliminary pages, placement, numbering and output validation.

**Toolbar / pointer procedure**

1. Open T-Page Generator from the Debug menu
2. Enter the required front-matter/page details, generate
3. then inspect placement, sequence, and page numbering in Braille Preview
4. Treat generated pages as drafts requiring proofreading

**Screen-reader / keyboard procedure**

1. Toggle Debug menu with `Ctrl+Shift+` (backtick)
2. then navigate by announced menu items
3. Dialog-specific field order must be verified

**Completion check**

- Generate a T-page from a controlled job specification; verify every required field, front-matter placement, page numbering, sequence, and braille output against the specification before accepting the generated pages.
