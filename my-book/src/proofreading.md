# Proofreading and quality checks

You cannot reliably check everything in one read. Do **one pass per kind of error**, and fix each error at the source.

**Tasks in this chapter**

- [Proofread a document](#proofread-a-document)
- [Use the six passes](#use-the-six-passes)
- [Proofread the saved BRF](#proofread-the-saved-brf)
- [Report a program error](#report-a-program-error)

## Proofread a document

**Also called:** check my work, quality check, proofreading passes

1. **Save**, and keep a copy before you change things.
2. Spell-check the print text. The 3.3 User Guide does not describe a spell check in BrailleBlaster, so check spelling in the source program before you import.
3. Work the [six passes](#use-the-six-passes) one at a time, writing each error in a log with its type.
4. Fix errors in the **source** (the file you can edit in the Print View). After each batch, look at the Braille View again.
5. **File > Export > Save BRF/PEF**.
6. [Proofread the saved BRF](#proofread-the-saved-brf).

**Habits that help:** proofread after a break, not straight after transcribing. Change the medium: if you wrote on screen, read the braille by finger. Use a second reader for work that matters. Keep an error log, because it shows which kind of error you make. Do not trust a generator: T-pages, TOCs and page numbers all need a human check.

**Done when:** all six passes are finished, no error in the log is still open, and the saved BRF has been read.

**Watch out:** fix errors in the source, never in the BRF.

**Related:** [Use the six passes](proofreading.md#use-the-six-passes), [Proofread the saved BRF](proofreading.md#proofread-the-saved-brf), [Report a program error](proofreading.md#report-a-program-error)

## Use the six passes

- **1. Accuracy.** Is every word, number and name the same as in print, with nothing added or missing? Look at: Print View beside the print source.
- **2. Structure.** Does every heading, list level, box and table have the right style? Look at: Style View and Breadcrumbs.
- **3. Emphasis and notes.** Is the emphasis that should be there present, and the rest absent? Does every note read correctly? Look at: Print View, then Braille View.
- **4. Math.** Is every expression flagged and translated as math, and nothing else flagged? Look at: Math elements (pink on screen), then the Braille View.
- **5. Page and volume.** Are print and braille page numbers right, the running head right, the volumes and TOC in agreement? Look at: Braille Preview, **Navigate > Go To Page**, Page Change List.
- **6. The braille.** Does the translation read correctly? Look at: Braille View and the saved BRF in the Braille Preview.

**By sight, speech or touch:** choose the medium that suits you for each pass. A second reader who uses a different medium catches different errors.

**Tools that find errors for you:**

- **Braille Preview** (`Alt+Home`): the **Find** box and the status line (page, line, cell).
- **Navigate > Go To Page** (`Ctrl+G`): check a page number against the print.
- **Page Change List**: every manual page-number change. See [Review page-number changes](page-control.md#review-page-number-changes).
- **Help > View Log** and the Exception Reporting window: software errors.

**Related:** [Proofread a document](proofreading.md#proofread-a-document), [Proofread the saved BRF](proofreading.md#proofread-the-saved-brf), [Report a program error](proofreading.md#report-a-program-error)

## Proofread the saved BRF

1. Go to **File > Open** and open the BRF. It opens in the **Braille Preview** and cannot be changed.
2. Read it from the first page to the last.
3. Check cells per line and lines per page against what you set.
4. Emboss one test page before a long run. See [Run a pre-flight check](output-and-embossing.md#run-a-pre-flight-check).

**Done when:** you have read the file from the first page to the last, and a test page has been embossed.

**Watch out:** do not edit the BRF. Fix the BBZ and export again.

**Related:** [Export a BRF or PEF](output-and-embossing.md#export-a-brf-or-pef), [Convert files from the command line](output-and-embossing.md#convert-files-from-the-command-line), [Make an eBraille file](output-and-embossing.md#make-an-ebraille-file), [Proofread a document](proofreading.md#proofread-a-document), [Use the six passes](proofreading.md#use-the-six-passes), [Report a program error](proofreading.md#report-a-program-error)

## Report a program error

**Also called:** crash, exception, error pop-up, bug

1. **Revert to your most recent save** and try again.
2. If an exception pop-up appears, select **Send Report** to send it to APH. **Don't Send Report** closes it without sending. APH asks users to report exceptions and not dismiss them.
3. For a report, include **Help > About BrailleBlaster** (the version), and optionally the log from **Help > View Log**.


**Done when:** the report has been sent, or you have saved the log for APH.

**Watch out:** **Help > Reset BB** deletes all user data. Use it only if APH support tells you to.

**Related:** [Install BrailleBlaster](install-and-help.md#install-brailleblaster), [Start BrailleBlaster on Windows](install-and-help.md#start-brailleblaster-on-windows), [Update BrailleBlaster](install-and-help.md#update-brailleblaster), [Get help and report a problem](install-and-help.md#get-help-and-report-a-problem), [Proofread a document](proofreading.md#proofread-a-document), [Use the six passes](proofreading.md#use-the-six-passes)

Further reading in the Training course (on GitHub, outside this manual): [Lesson 32, Proofreading and Quality Assurance](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/32-proofreading-and-quality-assurance.md) and [Lesson 53, Error Gallery](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/53-error-gallery.md).

Report a problem with this page: [open a GitHub issue form for this page](https://github.com/mrhunsaker/BrailleBlaster_Manual/issues/new?title=Problem%20on%20page%3A%20Proofreading%20and%20quality%20checks&body=Page%3A%20proofreading.md%0ATask%20or%20section%3A%0ABrailleBlaster%20version%20%28Help%20%3E%20About%29%3A%0AWhat%20I%20expected%3A%0AWhat%20happened%3A%0A%0ADo%20not%20include%20student%20information.). It opens outside this manual. Do not put student information in it.
