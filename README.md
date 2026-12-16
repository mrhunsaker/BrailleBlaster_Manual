# BrailleBlaster Manual

A step-by-step **lookup guide** for **APH BrailleBlaster 3.x**, updated for 3.3.
It is a reference to open when you have a job in front of you, not a course.
Find the task, follow the numbered steps, check the result.

- **Read the published guide:** https://mrhunsaker.github.io/BrailleBlaster_Manual/
- **Start with:** [Find a task](my-book/src/find-a-task.md)
- **Source curriculum:** https://github.com/mrhunsaker/BrailleBlaster_Training/tree/main
- **Keyboard and NVDA use:** [my-book/src/accessibility.md](my-book/src/accessibility.md)
- **What is and is not verified:** [my-book/src/verification.md](my-book/src/verification.md)

## What is in it

| Section | Contents |
| --- | --- |
| Tasks | Twelve chapters of task-based steps: interface and files, opening and importing, source preparation, emphasis and styles, page control, math, translation, tables and images, volumes and T-pages, output and embossing, proofreading, job management |
| Quick help | Job recipes, decision guides, and a symptom-based troubleshooting table |
| Reference | Shortcuts and menus, reference tables, glossary, verification status |

Each task gives **steps**, a **check**, and **watch-out** notes. Each chapter links to the Training lessons that explain the reasoning.

## Scope and accuracy

The procedures are drawn from the BrailleBlaster Training course, which follows
the BrailleBlaster 3.x User Guide. They are source-reviewed, but live
application and NVDA verification is still pending. Tools in the hidden
**Debug** menu (Volume Manager, TOC Builder, T-Page Generator) are experimental
in 3.x, and the manual says so where they appear. See the verification page
before using the guide as a tested accessibility resource.

## Build locally

Install mdBook and the document-generation dependencies, then run:

```sh
python3 scripts/check_companion_manual.py
cd my-book
mdbook build
mdbook serve
```

The PDF workflow has additional TeX and Pandoc dependencies. See
[CONTRIBUTING.md](CONTRIBUTING.md) and
[.github/workflows/build-pdf.yml](.github/workflows/build-pdf.yml).

## Maintaining the manual

`python3 scripts/check_companion_manual.py` runs every quality gate, and both workflows run it. After a new BrailleBlaster release, run `python3 scripts/release_audit.py <guide source>`. See [CONTRIBUTING.md](CONTRIBUTING.md) for the rules and `verification/release-audit.md` for the procedure.
