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
