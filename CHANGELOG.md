# Changelog

Historical entries below describe the curriculum at the time of each change; older lesson counts and unit structures are intentionally retained as history. The current maintained curriculum contains **54 numbered lessons in five units**: Units 1–4 (Lessons 1–32) form the core sequence, and Unit 5 (Lessons 33–54) is the supplemental Handbook. See `README.md` and `my-book/src/SUMMARY.md` for the current reading order.

All notable changes to this curriculum are recorded here. The format follows [Keep a Changelog](https://keepachangelog.com/), and versions follow [Semantic Versioning](https://semver.org/) with this meaning: **major** for a change in structure or lesson numbering, **minor** for new lessons, labs, or reference pages, and **patch** for corrections.

## [Unreleased]

### Added (maintenance and quality gates, pass 9)
- `data/shortcuts.json` and `data/menus.json` list every shortcut and menu path with its source. The checker fails on any that is not listed.
- `data/status.json` records what each page was checked against, its live-test status and what is unconfirmed. It builds the "Status by page" section of the verification page, and the checker fails if a "Training only" caveat has no matching entry.
- `scripts/release_audit.py` audits the manual against a new User Guide in one command, with `data/guide-headings.json` as the last-audit snapshot, and `verification/release-audit.md` describes the procedure.
- A "Report a problem with this page" link at the end of every page, written by `scripts/add_feedback_links.py` and checked.
- `verification/usability-test-protocol.md`, a results template, and a task template.
- Checker rules for email addresses, canonical lists, page status, feedback lines and the quick-reference cards.
- CONTRIBUTING sections on maintenance, versions and the changelog.
- `.gitignore` now ignores `__pycache__/`, `*.pyc` and `my-book/docs/`.

### Fixed (maintenance and quality gates, pass 9)
- The checker's own gate for table cells and link text, and the new shortcut gate, ignored text inside inline code. They now read it.

### Added (quick-reference cards, pass 8)
- **Quick-reference cards**: first ten minutes, top shortcuts, start and finish a job, and what went wrong. Each is on the new Quick-reference cards page with links to the full steps, as a one-page print file, and as a braille-ready text file that BrailleBlaster can open and save as a BRF.
- `data/cards.json` is the single source. `scripts/build_cards.py` generates the page and the files, and the checker fails if they are stale.
- `verification/check_card_fit.py` renders each print card to count pages and translates each braille-ready card with LibLouis to measure cells and lines.

### Added (worked examples, pass 7)
- A short **Example** under 16 high-risk tasks: headings, nested lists, tables, math (two), volume breaks, TOC, T-pages, the Contraction Relaxer, translation corrections, line numbers, print page numbers, image placeholders, command-line export, Find and Replace, and transcriber's notes. Each has a source, the steps, the result in words, and a pointer to the matching troubleshooting section.
- The relaxer example shows Braille ASCII made with LibLouis 3.40 and labelled as such.
- A **Practice files** section in the job recipes that links the Training course's Apache-licensed sample files.
- A lint rule that requires the 16 examples and limits each to 12 lines, worked-example tests H1 to H16 in `verification/test-plan.md`, and contributor rules for writing examples.

### Changed (accuracy and rules, pass 6)
- Heading mapping now follows *Braille Formats 2016* §4.2.1: with more than three print levels, Cell 7 is used only for the lowest level and Centered is extended upward. The old text sent the lowest levels to paragraph headings, which the standard does not say.
- The keep-or-ignore emphasis rules now cover §5.3.1 to §5.3.11, §5.4 and §5.5, including the cases where the change is noted on the Transcriber's Notes page. The decision guide matches.
- Removed the unsupported "about 40 cells by 25 lines" default, reworded the music braille statement to what the sources say, unified the script shortcut, reworded style group paths that are not literal menu items, and labelled Training-only content.
- Reference page now lists the current editions: UEB Rules Third Edition (2024), BF2016 with its 2024 errata and updates, and GSTG 2022.

### Added (accuracy and rules, pass 6)
- `verification/audit_against_guide.py`, which checks menu paths, shortcuts, Appendix B coverage and the margin formula against the guide, and `verification/verified-citations.json`, which the checker uses to fail on any Braille Formats section that was not read.

### Changed (accessibility of the manual, pass 5)
- Converted 32 tables whose cells were full sentences (Find a task, Troubleshooting, decision rules and others) to lists. The remaining tables are true comparisons with a header row.
- Rewrote 105 links. All 54 Training links in "Further reading" lines now carry the lesson number and title (38 of them were bare numbers) and the line says they leave the manual. 16 bare URLs became descriptive links, and 35 vague single-word links now use the target's heading.
- Wording is device-neutral: "select" for "click", and the context menu (`Shift+F10`) for "right-click". Checks that named only a colour now give the non-visual check first. Where the guide describes only a mouse route, the manual says so.
- Fixed ten lines with doubled bold markers (`****`) that my earlier table conversion introduced.

### Added (accessibility of the manual, pass 5)
- "Read this manual with a screen reader", "How keys are written" and "Other formats of this manual" on the accessibility page, and a statement that no dialog announcement has been confirmed.
- `scripts/make_text_edition.py`, which builds a plain-text edition that BrailleBlaster can open and save as a BRF.
- Checker rules for long table cells, vague link text, bare URLs, doubled bold markers, and Markdown left in the text edition.
- Keyboard-access tests G1 to G5 in `verification/test-plan.md`.

### Added (findability, pass 4)
- **Also called** lines on 90 tasks, with the plain words people use (for example "header" for a running head, "double sided embossing" for interpoint, "no contractions for a beginner" for the Contraction Relaxer).
- **Messages and what they mean**: every on-screen message quoted in the 3.3 guide and its command-line appendix, with the task that fixes it.
- **Related** links on 99 tasks, in both directions.
- **Most common jobs** table and a generated **All tasks by chapter** index in `find-a-task.md`. `scripts/build_task_index.py` builds it and the checker fails if it is stale.
- 28 glossary terms, and links from 51 glossary entries to the task where each matters.
- `scripts/search_probe.py` and `verification/search-queries.json`, which approximate the book's search for plain-word queries.

### Added (coverage gaps, pass 3)
- **Install, start, update, and get help** chapter, from APH's Download, System Requirements and FAQ pages and the 3.3 guide's Help section: system requirements, installing, starting BrailleBlaster on Windows, updating, and reporting problems.
- **What this manual does not cover** page, and a **Convert a file with Pandoc** task.
- Details from the APH FAQ: double spacing is basic, Six Key Mode is not recommended for general work, a BBZ can be retranslated but a BRF cannot, EPUB3 and `.xht` files open, and a sample NIMAS file is available for testing.
- Glossary terms: Bookmark, BrailleZephyr, Image placeholder, NIMAC, Production note, Reset BB.

### Changed (coverage gaps, pass 3)
- The volume, TOC and T-page chapter now says its steps come from the older January 2021 guide, as summarized in the Training, and may be out of date for 3.3.

### Changed (lookup usability, pass 2)
- Every task now ends with a **Check** (how to see it worked) or, for decision and planning tasks, a **Done when**. Every job recipe has a **Done when**.
- Added **Watch out** notes where a task has a real failure mode, and stated each caution once.
- Split the 10-step line-number task into "Add line numbers" and "Edit or remove a line number", and the 11-step formatting search into "Find formatted text" and "Replace formatting".
- Added `scripts/lint_tasks.py`, which the structural checker now runs: verb-first titles, at most nine steps per procedure, Check or Done when, and Watch out.

### Changed (verification against the 3.3 User Guide)
- Checked the whole manual against the BrailleBlaster 3.3 User Guide and its command-line appendix (`aphtech/brailleblaster-docs`), and corrected it.
- Corrected: Unwrap Element is documented in 3.3. ASCII Math Hub tab names. Save BRF/PEF saves one file. Find and Replace menu name, direction, capitalisation, and the rule that Replace does not change table text. Loadout `Alt+number` behaviour and persistence. Emphasis with no selection. `.xht` files open directly. Exception report buttons.
- Removed claims the guide does not support: the spell check and `F7`, Tools > Convert to Print Page Number, Edit > Paste as Math.
- Labelled the Volume Manager, TOC Builder, T-Page Generator, Alphabetic Reference tools, and eBraille export as Training-only and untested.

### Added (verification against the 3.3 User Guide)
- Links and bookmarks, footnotes and the note separation line, math templates and text grids, files from earlier BrailleBlaster versions, NIMAS markup and production notes, image placeholder details, page-number positions, embosser recommended values, Appendix A style names, and command-line details.
- `verification/test-plan.md` and `verification/pass1-findings.json`.

### Changed (restructure)
- **The Manual is now a task-based lookup guide, not a lesson-by-lesson companion.** The five lesson units and the labs-and-capstone page were replaced by twelve task chapters, each with numbered steps, a check, and watch-out notes. There is no reading order.
- Rebuilt from the full text of the BrailleBlaster Training course. Procedures now carry the concrete detail the Training documents: menu paths, dialog fields, option names, margins, and shortcuts, in place of the earlier "as named in the installed build" wording.
- The two parallel pointer and keyboard lists were merged into single procedures with shortcuts inline. A new section on the accessibility page explains how to reach any menu path by keyboard, with the menu Alt-key letters, which the maintainer has confirmed are standard in BrailleBlaster.
- `scripts/check_companion_manual.py` and `scripts/check_pdf_output.py` were rewritten for the new structure.

### Added (restructure)
- **Find a task** index, **job recipes**, nine **decision guides**, a symptom-based **troubleshooting** page that merges the Training troubleshooting and error-gallery tables, **reference tables** (heading, list and glossary margins, braille standards and profile names, file types), and a **glossary**.
- Chapters condensed from the Training handbook: source preparation (Word, LibreOffice, Google Docs, Markdown, LaTeX, text cleaning, PDF and OCR, package inspection), job management and privacy, embosser pre-flight and troubleshooting, and the command-line reference.

### Removed (restructure)
- Lesson IDs 01 to 54, the Unit 5 "reference review" scaffolding, and the nine labs and capstone. The useful workflows became job recipes.

### Added
- **Command-Line Reference** (`reference/command-line.md`) for BrailleBlaster 3.3: the `brailleblaster-cli` launcher, `export brf` and `export pef`, braille profiles, exit codes, and batch examples. A command-line section with practice and answer key in Lesson 13, and a batch-safety section in Lesson 49.
- Six Key Mode in the Table Editor (Lesson 25): a table-entry type chart, a how-to, practice Table E, and answer key.
- A "What changed in 3.3" box on the setup page.
- Glossary terms, troubleshooting rows, and error gallery rows E7 and E8 for the new behavior.
- `scripts/update_audit_prompt.json`, an LLM prompt specification for auditing the book against a new BrailleBlaster release for three kinds of change: new capabilities, relocated features, and new command-line tools.

### Changed (BrailleBlaster 3.3)
- **Contraction Relaxer** moved from a standalone Tools dialog into **Settings > Translation Settings**. Lesson 11, Lab 7, Lessons 1, 17, 28, and 29, Job Aid 5, drills F1 to F4, the decision trees, the error gallery, the glossary, the shortcuts page, and the instructor notes now describe the new path, the uncontracted-standard requirement, the removal of a "Fully Contracted" entry, and that the relax level is a BrailleBlaster setting and is not saved in the document.
- **Command line.** Lesson 19 no longer shows `brailleblaster export ebraille`. The launcher is `brailleblaster-cli`, and the guide lists only `brf` and `pef`, so the eBraille command is marked unverified.
- **BBZ is the default save format** and up to 10 documents can be open (Lesson 1, Lesson 49, glossary). The checker no longer bans that claim and now flags the old BBX-default and old-launcher wording.
- ASCII Math spacing note in Lesson 8, and `Ctrl+Shift+0`, `F3`/`Shift+F3`, and `F6`/`Shift+F6` on the shortcuts page.

### Changed
- **Repository reorganized.** The duplicate root-level `src/`, `theme/`, `scripts/`, `book.toml`, `SUMMARY.md`, `custom.css`, `catpuccin-latte.css`, and `BrailleBlaster_Training.pdf` were removed; `my-book/` is the single mdBook project.
- `build_script.sh` and `build_mdbook.sh` were combined into one `build_mdbook.sh`. It keeps the forms step and Biber support, and now stops with a clear message if `biber` or `makeindex` is needed but missing.
- The content-generation and export scripts moved from `tools/` and the root into `scripts/`. Workflows, templates, and documentation point to the new paths.
- `cleanup_admonition.sh` now lives only in `my-book/scripts/`, with the re-runnable backup behavior the build relied on.
- `UPSTREAM_ISSUES.md`, `VERIFICATION.md`, `PROFESSIONALIZATION_ROADMAP.md`, and `CURRICULUM_REVIEW.md` moved to `project-docs/`. Links in the book were updated.
- The README's links to book pages now point into `my-book/src/`.

## [2.3.0]

### Added
- **Unit 5: Handbook (supplemental)**, with 22 lessons (33 to 54): what makes a good source; Markdown, Word, LibreOffice and Google Docs; XML, DTBook, NIMAS, and MathML; the inside of DOCX, ODT, EPUB, eBraille, and BBX packages; LaTeX; text encoding and braille characters; PDFs, scans, and OCR; a Braille Formats crosswalk; quick-reference cards; page geometry and volume sizing; image description; a subject-area guide; job intake and the agency style sheet; file management and student privacy; embosser care; an accessible workflow; decision trees; an error gallery; and a model capstone job.
- A Unit 5 page with a placement table, and Unit 5 teaching notes.
- **`UPSTREAM_ISSUES.md`**, eight findings to report to the BrailleBlaster project, with a reproducible test set (`upstream-test-cases.zip`) and tested fixes for the two most serious.
- New sample files: `markdown-syntax-tour.md`, `line-block-test.md`, `word-05-braille-aware-styles.docx`, and `upstream-test-cases.zip`.
- Job Aids 10 to 13: the intake ticket, the agency style sheet, the embosser maintenance log, and the accessibility test log.
- Glossary terms, resources, and a section in the Pandoc Cookbook on previewing BrailleBlaster's own conversion.
- A "Handbook" note at the top of the lessons it supports.

### Changed
- `VERIFICATION.md` now separates what was run, read, computed, and cited, and lists what is not yet verified.
- The quality checker ignores Markdown examples inside code blocks when it checks links.
- **Capstone:** corrected "four print levels" to three, removed a duplicated heading, and linked the model walkthrough.
- **Lessons 1 and 4:** noted that a screen reader announces every Breadcrumbs change, and how to turn them off.
- The Pandoc Cookbook now uses `--math-method=mathml` and says that BrailleBlaster bundles its own Pandoc.

### Removed
- Orphaned files from the earlier structure (`BrailleBlaster/`, `Backmatter/`, `Contributors.md`, `indexing.md`), which had returned.

## [2.2.0]

### Added
- **Unit 4: Specialized Content**, with eight new lessons: 25 Tables, 26 Controlling the Page with Style Options, 27 Images and Tactile Graphics, 28 Editing the Translation, 29 UEB Technical Material and Other Codes, 30 Line Numbers, 31 Glossaries and Indexes, and 32 Proofreading and Quality Assurance (with a seeded-error exercise).
- Unit 4 page with a checkpoint and a table of where to teach each lesson, Unit 4 teaching notes, and a Proofreading Error Log job aid.
- `VERIFICATION.md`, recording what was checked against the BrailleBlaster source and what is still unverified.
- A manual fallback method for transcriber-generated pages and the table of contents (Lessons 23 and 24).
- Lesson 19: how to reach the eBraille exporter, the command-line `export` command, and the package layout.

### Changed
- **Lesson 11, Lab 7, Drill F, Job Aid 5, and instructor notes:** the Contraction Relaxer is a document-level, cumulative, unit-based tool with no shortcut. `Ctrl+Shift+T` and `Ctrl+D` belong to Change Translation.
- **Lessons 23 and 24, capstone, Unit 3 page:** the TOC Builder, Volume Manager, and T-Page Generator are in the hidden Debug menu in the current 3.x source. Each lesson now says how to find them.
- **Shortcuts page:** rebuilt from Appendix B of the 3.x User Guide, including style loadouts.
- **Lesson 1:** menu map rebuilt from the source, with the Debug menu and the correct Help menu items.
- **Lesson 20:** added the Production Note Manager and Book Tree paths.
- **Lesson 7:** points to Lesson 29 for UEB Technical Material.
- `File > Export > Save BRF/PEF` restored as the correct path.
- The quality checker now also rejects the corrected mistakes listed above.

### Fixed
- Removed references to a **Help > Search** menu item and a **Style Appendix** in the Help menu, which do not exist in 3.x.

## [2.1.0]

### Added
- **Labs 1 to 9** that use real files, with a Labs overview page.
- **Sample Files** page and a generator (`tools/build_samples.py`) that builds Word, ODT, EPUB, LaTeX, Markdown, HTML, NIMAS-style, and plain-text practice files.
- **Practice Drill Bank** with answer keys.
- **Job Aids**: style map, import log, embosser profile log, page numbering plan, relaxation plan, volume plan, production checklist, and production log.
- **Pandoc Cookbook** and **Policy and Standards Background**.
- Instructor Guide: strategy, pitfalls, practice tiers, and companion practice for all 24 lessons, plus twelve **Session Plans**.
- `tools/check_book.py` and a CI workflow that runs it.
- `PROFESSIONALIZATION_ROADMAP.md`, `CONTRIBUTING.md`, `CITATION.cff`, and issue and pull-request templates.
- Practice callouts in lessons that link to labs, drills, and samples.
- Source Citations for Lessons 2, 10, 12, 13, and 20.

### Changed
- **Lesson 1:** the default save format is BBX (BBZ is a zipped NIMAS file set); added the Navigate menu, the three Braille Preview navigation modes, toolbar and icon options, and the list of supported file types.
- **Lesson 23:** added the Volume Manager (Smart Volumes) and TOC Builder workflow from the official guide.
- **Lesson 24:** added the guidance to generate T-pages last and to edit them only inside the generator, and described the four tabs.
- **Capstone:** the deliverable is a `.bbx` file, and volume breaks use the Volume Manager.
- **Shortcuts, Glossary, Lesson 13:** the BRF/PEF save path is **File > Save BRF/PEF** (under **File > Export** in some releases).

### Removed
- Orphaned files from the earlier structure (`BrailleBlaster/`, `Backmatter/`, `Contributors.md`, `indexing.md`).

## [2.0.0]

### Changed
- Restructured the repository from an OpenSCAD course scaffold into a BrailleBlaster curriculum with 24 lessons in three units, a capstone, an Instructor Guide, and a reference section. See `CURRICULUM_REVIEW.md`.
