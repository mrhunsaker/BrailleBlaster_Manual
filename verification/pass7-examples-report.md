# Pass 7: worked examples

## What was added

Sixteen short examples, one under each of these tasks. Each is a bulleted **Example** with a source, the steps, the result described in words, and a link to the matching troubleshooting section or message.

| Task | What the example shows |
| --- | --- |
| Apply heading levels | Three levels, and the four-level mapping (§4.2.1) |
| Apply list styles | A two-level list, with the margins each item gets |
| Create a table | A three-by-three simple table |
| Flag text as math | One equation inside a sentence |
| Build an equation in the ASCII Math Hub | A fraction |
| Insert a volume break | A four-chapter book split into two volumes |
| Build a TOC by hand | Checking a TOC entry with Go To Page |
| Build T-pages by hand | A two-line title page numbered t1 |
| Relax contractions for a learner | The same phrase at two levels, with Braille ASCII |
| Correct a translation | A made-up place name |
| Add line numbers | Four lines of original verse |
| Add print page numbers | A page break in the middle of a paragraph |
| Reserve space for a graphic | A 12-line placeholder |
| Convert files from the command line | A working command and a failing one |
| Find and replace text | Match Case on and off |
| Add a transcriber's note | An inline note |

## How the examples were checked

- **Source text.** Every example's text is original, with invented names and no student information, so no copyrighted text is reproduced.
- **Numbers and rules.** Each was checked against the 3.3 guide or, for headings, BF §4.2.1. The guide confirms the list margins, the Find and Replace capitalisation rule, the default of 2 cells between table columns, the command syntax and the `Ctrl+5` print page number.
- **Braille.** The only braille shown is the relaxer example. It was made with LibLouis 3.40 (the engine BrailleBlaster uses) and the UEB tables, with a Braille ASCII display table. The text says it is not BrailleBlaster's own output, and that BRF files may use uppercase or lowercase letters.
- **Examples are limited to 12 lines** and the linter fails if one is missing or too long.

## What this pass did not do

- **No example has been run in BrailleBlaster.** The results are what the guide says should happen. Tests H1 to H16 in `verification/test-plan.md` are for someone to run each one and record any difference.
- **The volume-break and TOC examples depend on the Training.** The Volume Manager is not in the 3.3 guide, and the example says so.
- **The relaxer example uses only Unit 3.** The partial levels (Units 5 and up) were not translated, because LibLouis does not offer them. BrailleBlaster's relaxer is its own feature.
- **The "correct a translation" example is hypothetical.** It does not show a real mistranslation, because none is documented.
- **No expected NVDA announcement** is given in any example.

## Next

Pass 8 (quick-reference cards) can reuse these confirmed results. Pass 9 (maintenance and quality gates) would add the release-audit procedure that reruns the guide audit and the worked-example tests when a new BrailleBlaster version appears.
