# BrailleBlaster Manual

A task-oriented companion guide for **APH BrailleBlaster 3.x**, updated for
3.3. It follows the 54-lesson training curriculum and adds nine integrated
labs plus a capstone.

- **Read the published guide:** https://mrhunsaker.github.io/BrailleBlaster_Manual/
- **Source training curriculum:** https://github.com/mrhunsaker/BrailleBlaster_Training/tree/main
- **Accessibility conventions:** [my-book/src/accessibility.md](my-book/src/accessibility.md)
- **Verification status and release gate:** [my-book/src/verification.md](my-book/src/verification.md)

## Scope

Units 1–4 (Lessons 1–32) contain operational BrailleBlaster procedures with
pointer/toolbar and keyboard/NVDA routes. Unit 5 (Lessons 33–54) is a
supplemental reference handbook, not a set of additional executable
BrailleBlaster procedures.

The manual is source-reviewed, but live application and NVDA verification
remain pending. Do not treat a documented menu path or shortcut as proof of
screen-reader usability. See the verification register before using the guide
as a tested accessibility resource.

## Build locally

Install mdBook and the document-generation dependencies, then run:

```sh
python3 scripts/check_companion_manual.py
cd my-book
mdbook build
mdbook serve
```

The PDF workflow has additional TeX/Pandoc dependencies; see
[CONTRIBUTING.md](CONTRIBUTING.md) and
[.github/workflows/build-pdf.yml](.github/workflows/build-pdf.yml).
