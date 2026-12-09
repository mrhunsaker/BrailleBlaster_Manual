# Labs and capstone workflows

The source curriculum defines nine integrated labs and a capstone. Original input files and source examples belong to the [BrailleBlaster Training curriculum and sample-material repository](https://github.com/mrhunsaker/BrailleBlaster_Training). This manual does not invent substitute sample documents. If a referenced input is unavailable, record that fact and do not claim the lab was completed.

## Lab execution protocol

For every lab, record BrailleBlaster version/build, Windows version, NVDA version, and relevant configuration. Preserve the original source and work on a copy. Complete the pointer route, repeat using Windows 11 + NVDA, compare the result with the source and expected result, and record pass/fail, defects, and evidence in the [verification register](verification.md).

> [!WARNING]
> A successful import, save, export, or emboss operation is not proof of transcription accuracy or accessibility. Human review remains mandatory.

## Lab 1 — Rescue a poorly formatted Word document

**Prerequisites and inputs:** Supplied DOCX with inconsistent styles, headings, lists, or structural defects; original DOCX; BrailleBlaster 3.x.

**Procedure:**
1. Duplicate the DOCX and open the working copy with `Ctrl+O`.
2. Inspect Print View and Style View before editing; inventory incorrect or missing semantic structures.
3. Apply appropriate style loadouts and levels to headings, lists, containers, and body text. Do not repair layout with repeated spaces.
4. Inspect breadcrumbs, nesting, continuation lines, and paragraph boundaries after each repair.
5. Compare text, tables, images/captions, equations, footnotes, and page breaks with the original.
6. Save the repaired document under a new name.

**Expected result:** A structurally consistent editable document whose content and meaningful source structures are preserved.

**Keyboard route:** `Ctrl+O`; documented loadout shortcuts; `Alt+1`–`Alt+8` for style levels; `Ctrl+Up`/`Ctrl+Down` for element review; `Ctrl+S` to save. Confirm dialog labels with NVDA.

**QA checklist:** Heading hierarchy; list levels; container boundaries; table/image/equation retention; no text loss; source comparison; saved working copy.

## Lab 2 — Import comparison

**Prerequisites and inputs:** The same content supplied in two or more formats from the curriculum sample set; untouched originals.

**Procedure:**
1. List each source format, filename, and application/version.
2. Import each format separately into a fresh BrailleBlaster document using `Ctrl+O`.
3. Inspect headings, lists, emphasis, tables, images, equations, footnotes, metadata, and reading order.
4. Record structures preserved, flattened, omitted, or changed before repairing anything.
5. Repeat only necessary repairs and compare effort and output quality.
6. Save each imported result under a distinct filename.

**Expected result:** A documented format comparison and a justified import workflow based on structure preservation.

**Keyboard route:** `Ctrl+O`; navigate the file chooser with Tab/arrows/Enter; inspect elements with `Ctrl+Up`/`Ctrl+Down`; use labelled controls and NVDA announcements.

**QA checklist:** Inputs identified; raw import results recorded; structure loss documented; repaired copies distinguished; workflow recommendation justified.

## Lab 3 — When LaTeX misbehaves

**Prerequisites and inputs:** Supplied LaTeX source containing expressions that do not import or translate as intended; preserve source and required package files.

**Procedure:**
1. Inspect the source and identify the failing expression, macros, packages, and dependencies.
2. Reproduce the import/conversion and capture actual output and error behavior.
3. Determine whether the cause is unsupported markup, missing dependency, malformed source, or conversion limitation.
4. Where the curriculum calls for it, reconstruct the expression with ASCII Math Hub or Spatial Math Editor.
5. Inspect the parsed expression before insertion; verify grouping, symbols, spacing, and row/column relationships.
6. Proofread the resulting braille in context and compare it with the mathematical source.

**Expected result:** A corrected expression with a documented cause and verified print/braille representation.

**Keyboard route:** Navigate to Math tools through the announced menu; use Tab/Shift+Tab in labelled editor controls. Do not infer unverified accelerators.

**QA checklist:** Source preserved; failure reproduced; expression semantically correct; math code appropriate; translation checked in context; issue documented.

## Lab 4 — A NIMAS-style file

**Prerequisites and inputs:** Supplied NIMAS/DTBook package including XML, OPF/manifest, images, and related resources where provided.

**Procedure:**
1. Preserve the original package and inspect its file inventory and manifest.
2. Open the supplied package/XML using the supported File > Open workflow.
3. Open Book Tree with `Alt+End`; inspect hierarchy, headings, and section order.
4. Check referenced images, math, tables, metadata, and package resources.
5. Compare representative passages and structural boundaries against the original package.
6. Record missing resources or import losses; save the working document separately.

**Expected result:** An imported document with an understood source hierarchy and a record of missing or altered package content.

**Keyboard route:** `Ctrl+O`, `Alt+End`, arrow navigation in Book Tree, Enter to select/open an announced node, and `Ctrl+Up`/`Ctrl+Down` for document elements.

**QA checklist:** Package inventory; manifest/resources; Book Tree hierarchy; reading order; images/math/tables; metadata; source comparison.

## Lab 5 — Page properties and the test embosser

**Prerequisites and inputs:** Supplied test document, job-specific page dimensions and margins, configured embosser, correct paper, and authorization for a controlled test.

**Procedure:**
1. Confirm embosser model, connection, paper, and safe test conditions.
2. Set Page Properties to the documented job dimensions and margins.
3. Configure Embosser Settings for the actual device; record selected device and settings.
4. Export a test BRF/PEF or emboss only the controlled sample.
5. Compare physical output with the job specification: page dimensions, margins, line/cell capacity, orientation, and clipping.
6. Correct settings and repeat the controlled test if necessary; do not send production work until approved.

**Expected result:** A documented page/embosser configuration and test output that matches specified geometry.

**Keyboard route:** Use announced Settings and File > Export menus; navigate labelled dialog controls with Tab/Shift+Tab and confirm values. `Ctrl+E` is the documented Emboss shortcut.

**QA checklist:** Correct device; page size/margins; paper; export format; physical test; clipping/alignment; recorded configuration and approval.

## Lab 6 — Running heads and page numbers

**Prerequisites and inputs:** Supplied multi-page document with print page references and required running-head text.

**Procedure:**
1. Save a working copy and confirm pagination requirements.
2. Configure page numbers in Settings > Page Numbers.
3. Insert the running head using Insert > Running Head.
4. Use Edit > Edit Page Number where an existing number needs correction.
5. Inspect Braille Preview at the beginning, middle, end, and relevant section/volume boundaries.
6. Reconcile page sequence and running-head content with the job specification and TOC.

**Expected result:** Correct running heads and consistent page numbering across the document.

**Keyboard route:** Use announced Settings, Insert, and Edit menus; `Ctrl+5` converts selected text to a print page number; `Alt+Home` opens Braille Preview.

**QA checklist:** Header wording; print/braille numbering; sequence; section boundaries; TOC references; preview inspection.

## Lab 7 — Choosing the right translation control

**Prerequisites and inputs:** Supplied controlled text/math examples requiring different translation behaviors.

**Procedure:**
1. Create a working copy and identify intended translation behavior for each example.
2. Select only the target region.
3. Compare Math Translation (`Ctrl+M`), Uncontracted (`Ctrl+Shift+T`), and Direct (`Ctrl+D`) only where appropriate.
4. Inspect Braille View and surrounding context after each operation.
5. Confirm the change affects only the intended selection and source text remains intact.
6. Record the reason for selecting each control.

**Expected result:** Each example uses the correct translation mode with no unintended changes to adjacent content.

**Keyboard route:** Use the documented shortcuts above; confirm selection boundaries before applying and verify the result in Braille View.

**QA checklist:** Correct target selection; rationale for mode; correct braille; adjacent text unchanged; save/reopen persistence.

## Lab 8 — A safe find-and-replace cleanup

**Prerequisites and inputs:** Supplied document with known repeated text or formatting defects and a list of intended replacements.

**Procedure:**
1. Save a working copy and record expected match scope/count.
2. Open Find and Replace with `Ctrl+F`.
3. Enter search and replacement values; inspect case, whole-word, scope, and formatting options.
4. Replace one occurrence first.
5. Inspect changed text and surrounding formatting; undo if incorrect.
6. Only after the single replacement is correct, use Replace All.
7. Search again, reconcile remaining matches with the expected count, and inspect representative contexts.

**Expected result:** All intended occurrences are changed and no unrelated text or formatting is altered.

**Keyboard route:** `Ctrl+F`, `F3` next match, `Shift+F3` previous match, and Tab through labelled options. Activate Replace All only after reading scope and options.

**QA checklist:** Working copy; match scope; single-test replacement; formatting preserved; count reconciled; unintended changes absent.

## Lab 9 — Special structures studio

**Prerequisites and inputs:** Supplied examples containing containers, plays, poems, nested lists, tables, and other special structures.

**Procedure:**
1. Create a working copy and inventory each special structure in the source.
2. Apply the corresponding style loadout and level to each structural block.
3. Inspect container boundaries and breadcrumbs; confirm nested elements remain inside the intended parent.
4. Verify poetry lineation, play/dialogue structure, list nesting, and table relationships independently.
5. Compare Style View, Braille View, and Braille Preview with the source.
6. Save the result and record any structure that cannot be represented faithfully.

**Expected result:** Special structures are represented semantically and consistently, without using typed spaces for layout.

**Keyboard route:** Use Poetry (`Ctrl+Shift+P`), Plays (`Ctrl+Shift+A`), and Lists (`Ctrl+Shift+L`) loadouts; apply levels with `Alt+1`–`Alt+8`; inspect with element navigation.

**QA checklist:** Structure inventory; correct loadouts/levels; container boundaries; list/table semantics; poetry/play layout; braille and page preview; source comparison.

## Capstone — Transcribe a textbook chapter

**Prerequisites and inputs:** Supplied textbook chapter and associated assets; written delivery requirements; target code/format; page and volume specifications; tactile-graphics requirements if applicable.

**Procedure:**
1. Complete job intake: audience, braille code, deliverables, deadlines, page/volume rules, and quality requirements.
2. Preserve and assess the source. Record formats, semantic quality, missing assets, math, tables, images, and OCR risks.
3. Select and document the import workflow; retain an untouched original and named working copy.
4. Import and repair semantic structure. Verify headings, lists, tables, notes, reading order, and source fidelity.
5. Handle mathematics using the required code and editor; verify expressions in context.
6. Review images and tactile graphics; create/commission descriptions or graphics as required and track outstanding assets.
7. Configure page properties, running heads, page numbers, volume planning, TOC, and T-pages as required.
8. Proofread the editable document against print in separate content, structure, emphasis/notes, math, and pagination passes.
9. Proofread final braille output, including page/volume boundaries and special structures.
10. Export specified BRF/PEF/eBraille deliverables and validate each format independently.
11. Complete handoff with filenames, version/configuration notes, QA record, unresolved issues, and approval.

**Expected result:** A complete, traceable textbook chapter package that meets delivery requirements and has passed human QA.

**Keyboard route:** Apply relevant tested procedures from Units 1–4. Record shortcuts, menu navigation, and NVDA announcements for each operation; do not claim a step is screen-reader tested until performed on the named configuration.

**QA checklist:** Intake; source integrity; import; semantic structure; math; images/graphics; pagination/volumes; TOC/T-pages; source proofread; braille proofread; format validation; handoff; approval.

> [!WARNING]
> A generated artifact is not approved for delivery until a person has completed required QA. Successful export or emboss does not establish that braille, page layout, math, images, or reading order are correct.
