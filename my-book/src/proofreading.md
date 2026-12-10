# Proofreading and quality checks

You cannot reliably check everything in one read. Do **one pass per kind of error**, and fix each error at the source.

**Tasks in this chapter**

- [Proofread a document](#proofread-a-document)
- [Use the six passes](#use-the-six-passes)
- [Proofread the saved BRF](#proofread-the-saved-brf)
- [Report a program error](#report-a-program-error)

## Proofread a document

1. **Save**, and keep a copy before you change things.
2. Run **Tools > Spell Check** (`F7`) on the print text.
3. Work the [six passes](#use-the-six-passes) one at a time, writing each error in a log with its type.
4. Fix errors in the **source** (the file you can edit in the Print View). After each batch, look at the Braille View again.
5. **File > Export > Save BRF/PEF**.
6. [Proofread the saved BRF](#proofread-the-saved-brf).

**Habits that help:** proofread after a break, not straight after transcribing. Change the medium: if you wrote on screen, read the braille by finger. Use a second reader for work that matters. Keep an error log, because it shows which kind of error you make. Do not trust a generator: T-pages, TOCs and page numbers all need a human check.

## Use the six passes

| Pass | Question | Where to look |
| --- | --- | --- |
| 1. Accuracy | Is every word, number and name the same as in print, with nothing added or missing? | Print View beside the print source |
| 2. Structure | Does every heading, list level, box and table have the right style? | Style View and Breadcrumbs |
| 3. Emphasis and notes | Is the emphasis that should be there present, and the rest absent? Does every note read correctly? | Print View, then Braille View |
| 4. Math | Is every expression flagged and translated as math, and nothing else flagged? | Pink text in the Print View, then Braille View |
| 5. Page and volume | Are print and braille page numbers right, the running head right, the volumes and TOC in agreement? | Braille Preview, **Navigate > Go To Page**, Page Change List |
| 6. The braille | Does the translation read correctly? | Braille View and the saved BRF in the Braille Preview |

**By sight, speech or touch:** choose the medium that suits you for each pass. A second reader who uses a different medium catches different errors.

**Tools that find errors for you:**

- **Braille Preview** (`Alt+Home`): the **Find** box and the status line (page, line, cell).
- **Navigate > Go To Page** (`Ctrl+G`): check a page number against the print.
- **Page Change List**: every manual page-number change. See [Review page-number changes](page-control.md#review-page-number-changes).
- **Help > View Log** and the Exception Reporting window: software errors.

## Proofread the saved BRF

1. Go to **File > Open** and open the BRF. It opens in the **Braille Preview** and cannot be changed.
2. Read it from the first page to the last.
3. Check cells per line and lines per page against what you set.
4. Emboss one test page before a long run. See [Run a pre-flight check](output-and-embossing.md#run-a-pre-flight-check).

If you find an error, fix the BBZ and export again. Do not edit the BRF.

## Report a program error

1. **Revert to your most recent save** and try again.
2. If a pop-up appears, use the button **Tell APH About This Error So They Can Fix It**. Do not dismiss it.
3. For a report, include **Help > About BrailleBlaster** (the version), and optionally the log from **Help > View Log**.

Do not use **Help > Reset BB** unless APH support tells you to. It deletes all user data.

Further reading: Training [Lesson 32](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/32-proofreading-and-quality-assurance.md), [53](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/53-error-gallery.md).
