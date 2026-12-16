# Contributing

Corrections are welcome. Menu paths, shortcuts, and screen-reader behavior can
vary by BrailleBlaster release, so reports and changes must distinguish
source-reviewed information from behavior verified in a running application.

## Report a problem

Open an issue and include:

- the lesson or lab and the specific step;
- BrailleBlaster version/build and operating system;
- what the manual says, what you observed, and what you expected;
- screen reader and version, if assistive-technology behavior is involved.

Do not include student-identifying information in examples or test evidence.

## Change the book

1. Edit manuscript files in `my-book/src/`. Do not edit generated output in
   `my-book/docs/`.
2. Keep the manual a **lookup guide**. Write tasks, not lessons: no learning
   objectives, practice sets or answer keys. Each task page section has a short
   title, numbered steps, a **Check** line where useful, and **Watch out** notes.
3. Every `Menu > Item` path must be reachable by keyboard. Give the shortcut
   in brackets where one exists, and keep the menu-key table on the
   accessibility page accurate.
4. If you change a menu path, shortcut, control name, or screen-reader claim,
   state the exact BrailleBlaster build and test configuration used. If it was
   not tested live, label it as source-reviewed or pending verification.
5. Run the structural check and HTML build before opening a pull request:

   ```bash
   python3 scripts/check_companion_manual.py
   cd my-book
   mdbook build
   ```

6. The PDF workflow also runs `scripts/check_pdf_output.py` against the
   generated PDF. A successful text/integrity check does not establish visual
   layout, reading order, tagged-PDF accessibility, braille correctness, or
   NVDA usability.

## Repository layout

| Path | Purpose |
| --- | --- |
| `my-book/src/` | Markdown manuscript: task chapters, quick-help pages, reference pages, accessibility guidance, and the verification page. |
| `my-book/book.toml` | mdBook configuration and PDF/Pandoc output settings. |
| `my-book/custom.css` and `my-book/scripts/` | HTML styling and mdBook/Pandoc preprocessors. |
| `scripts/` | Downloadable-form generation and structural/PDF validation checks. |
| `.github/workflows/` | HTML/Pages and PDF build workflows. |

## Content standards

- Cite *Braille Formats 2016* sections when stating a formatting rule.
- Use plain language for learners who may use a screen reader or braille
  display. Do not rely on color, spatial position, or icon appearance alone.
- Provide text alternatives for meaningful images.
- Use original sample text or record its source and license.
- Do not reproduce copyrighted passages; link to and summarize sources.
- Describe unverified behavior as expected or pending, not as confirmed.
- Do not mark a procedure screen-reader tested until it has been completed
  end-to-end on the named configuration and recorded in the verification
  register.

## Task format (enforced by `scripts/lint_tasks.py`)

Every `##` section in a task chapter is one task. Write it so a person can use it with no earlier reading.

1. Start the title with a verb (for example "Insert a page break").
2. Use numbered steps, one action each, and no more than nine per procedure. Split longer ones into `###` procedures or separate tasks.
3. Write menu paths as **Menu > Item** with the shortcut in brackets.
4. End the steps with **Check:** (how to see that it worked). For a pure decision or planning task, use **Done when:** instead.
5. Add **Watch out:** for any real way the task goes wrong. A task that only changes what you see, or only records a decision, may be listed in `WATCH_OPTIONAL` in the script, with a reason.
6. State each caution once. Do not repeat it in the body and in Watch out.
7. Run `python3 scripts/check_companion_manual.py` before you commit. It runs the task linter.

## Findability

When you add or rename a task:

1. Add an **Also called:** line under the heading with the words a transcriber would use, such as "header" for a running head. Do not invent synonyms. Use words from the guide, from braille practice, or from what users say.
2. Add a **Related:** line linking to the tasks people do next to it, and add the reverse link on each of those.
3. If the task can show a message on screen, add it to `my-book/src/messages.md`, quoted exactly.
4. Run `python3 scripts/build_task_index.py` to refresh the "All tasks by chapter" list in `find-a-task.md`. The checker fails if it is out of date.
5. Add a glossary entry for any new term, with a link to the task where it matters.
6. Optional: build the book, then run `python3 scripts/search_probe.py` with queries in `verification/search-queries.json`. It approximates the book's search and shows which plain-word queries find the right task.

## Accessible writing (enforced by `scripts/check_companion_manual.py`)

The readers use screen readers, so the manual is written for the ear as well as the eye.

1. Use a table only for a real comparison, such as shortcuts, margins or a format mapping. Put sentences in a list. No table cell may be longer than 120 characters.
2. Make link text say where the link goes. Never use "here" or a bare number. Write a web address as a link with descriptive text, not as a bare URL.
3. Do not put `****` in the text. It means a bold span was wrapped in another bold span.
4. Say "select", not "click", and "context menu", not "right-click". Where the guide gives only a mouse route, say so and say that no keyboard route is confirmed.
5. Never rely on colour alone. If a Check mentions a colour, put the non-visual check first.
6. Do not state what a screen reader announces unless it has been tested and recorded.
7. The plain-text edition (`python3 scripts/make_text_edition.py`) must build with no Markdown left in it.

## Citing standards

Cite a section of *Braille Formats 2016* only after you have read that section in BANA's web edition, and add it to `verification/verified-citations.json`. Write it with the section sign, for example §4.2.1, not "Sec." The checker fails on any other section number. Do not cite UEB or tactile-graphics rule numbers that you have not read. To repeat the mechanical checks against the User Guide, run `python3 verification/audit_against_guide.py <path to brailleblaster-docs/source>`.

## Worked examples

A worked example is a short **Example:** list under a task's Check line, with a source, the steps, a result and a pointer to the matching troubleshooting section. The tasks that must have one are listed in `scripts/lint_tasks.py`.

1. Keep it to 12 lines. Anything longer belongs in the Training course.
2. Write every source text yourself. Do not copy from textbooks, braille guidelines or any other copyrighted work. Use invented names and no real student information.
3. State only results that a source confirms. Describe the result in words, in terms of the Print View, Braille View, Style View or Braille Preview.
4. Show braille only if you made it with a translator, say which one and its version, and say it is not BrailleBlaster's own output.
5. Add a matching row to the worked-example tests in `verification/test-plan.md`.

## Quick-reference cards

The four cards on `quick-cards.md` are generated. Edit `data/cards.json`, never the page or the files in `my-book/src/cards/`, then run `python3 scripts/build_cards.py`. The checker fails if any generated file is out of date.

1. Print layout: each card is a one-page HTML file with print styles for letter paper, in `my-book/src/cards/<id>.html`.
2. Braille-ready layout: each card is a text file with one entry per line, in `my-book/src/cards/<id>.txt`. BrailleBlaster opens it as plain text, one Body Text paragraph per line, and saves a BRF.
3. Limits, set in `data/cards.json`: entries of at most 36 cells, and at most 22 lines. The builder checks length in characters, and `verification/check_card_fit.py` measures the real translation with LibLouis and renders each print card to count pages. Run it after any change.
4. Keep braille widths in mind. A symbol such as `>` costs two cells and a capital adds an indicator, so write short entries and measure.
5. Only put a problem on the "What went wrong" card if the 3.3 guide documents it.

## Maintenance

- **Keep the lists in step.** Every shortcut and menu path in the manual must be in `data/shortcuts.json` or `data/menus.json` with its source, and the checker fails on any that is not. Every page that carries a "Training only" or "not in the 3.3 guide" caveat must have matching entries in `data/status.json`.
- **After a BrailleBlaster release,** follow `verification/release-audit.md`.
- **To test the manual with people,** follow `verification/usability-test-protocol.md`.
- **To add a task,** copy `verification/task-template.md`.
- **Feedback.** Every page ends with a link that opens a GitHub issue for that page. `python3 scripts/add_feedback_links.py` writes them, and the checker fails if one is missing. The repository must have Issues turned on for the links to work.
- **Privacy.** The checker rejects email addresses in the pages. Never put student information in an example, an issue or a test record.

## Versions and the changelog

Set `version.json` for the manual, not for BrailleBlaster.

- **Patch** (for example 3.0.1): a typo, a broken link, a reworded sentence, or a corrected number.
- **Minor** (3.1.0): a new task, example, card, page or glossary term, or updated steps for the same BrailleBlaster version.
- **Major** (4.0.0): a restructure, or a move to a new BrailleBlaster version.

Add a CHANGELOG entry for every change, under the sections Added, Changed or Fixed. Say what changed and why, name the source you checked it against, and say what was not checked.
