# Pass 5: accessibility of the manual itself

## What was measured

| Measure | Before | After |
| --- | --- | --- |
| Pages with one level-1 heading and no skipped levels | all | all |
| Tables | 67 | 35 |
| Tables with a cell over 100 characters | 15 | 1 |
| Longest table cell | 246 characters | 115 characters |
| Links with a bare number, a pronoun or vague one-word text | 85 | 0 numeric; 5 one-word in-page contents entries remain |
| Bare URLs in running text | 16 | 0 |
| Doubled bold markers (`****`) | 10 | 0 |
| Plain-text edition | none | builds clean |

The one table that still has a cell over 100 characters is the Enabling Technologies values table (115 characters), which is a true comparison and is under the checker's 120 limit. The five one-word links are in-page contents entries whose text is the heading they jump to, such as "Images". One-word links to a whole page, such as "Troubleshooting", were kept by design.

## What changed

- **Tables to lists.** 32 tables with sentence cells (Find a task, Troubleshooting, decision rules, import and style choices) are now lists. The 35 that remain are comparisons: shortcuts, margins, format mappings, level lists and key tables.
- **Link text.** 105 links were rewritten so they make sense out of context, as in a screen reader's links list. Training links also say they leave this manual.
- **Device-neutral wording.** "Click" became "select", and "right-click" became the context menu (`Shift+F10`).
- **Colour.** Checks that named only a colour now give the non-visual check first.
- **A defect from my own earlier work.** Converting tables to lists produced ten lines with doubled bold markers (`****Auto**.**`). They read badly by ear. They are fixed, and the checker now fails on them.
- **New guidance** on the accessibility page: how the manual is built and how to move through it, how keys are written, and which other formats exist.
- **Plain-text edition.** `scripts/make_text_edition.py` writes one text file, one paragraph per line, which BrailleBlaster can open and save as a BRF.
- **Checker rules** now enforce table cell length, link text, bare URLs, doubled bold and a clean text edition.

## What this pass did not do

- **No NVDA testing.** The manual still does not say what NVDA announces for any dialog. It says so on the accessibility page. Tests C1 to C7 and G1 to G5 are for someone running NVDA.
- **Mouse-only steps remain.** The 3.3 guide describes no keyboard route for following a link with `Ctrl+Click`, for viewing an image placeholder's image, or (with certainty) for the Breadcrumbs **CONTAINER** button. The manual says so and gives a fallback where a standard one exists. Tests G1 to G3 would settle them.
- **Accessible PDF is not confirmed.** The PDF build checks text and integrity only. Whether it is tagged has not been checked.
- **No BRF was produced.** The text edition is the route to one, through BrailleBlaster, and the result needs proofreading. A quick-reference set built for braille comes in pass 8.
- **NVDA key names** on the accessibility page are standard browse-mode keys, and I did not test them against this site.
- **The site's own search keys** (`S` and `/`) may be captured by browse mode. The manual says to use Find a task if so.

## Next

Pass 6 (accuracy and rules) is the natural next step. It checks every number and every citation of Braille Formats, UEB or the tactile-graphics guidelines against the sources, and looks for contradictions between chapters.
