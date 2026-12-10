# BrailleBlaster Manual

A step-by-step lookup guide for **APH BrailleBlaster 3.x** (updated for 3.3).

This is a reference, not a course. Open it when you have a job in front of you, find the task, and follow the numbered steps. There is no reading order. Every chapter starts with a list of the tasks it covers, and every task can be used on its own.

**Start with [Find a task](find-a-task.md).** It lists what you might want to do, and where the steps are.

## In a hurry: source file to BRF

This is the whole production path in eight steps. Each step links to the chapter that has the detail.

1. **Protect the original.** Copy the source file and work on the copy. [Job management](job-management.md#set-up-a-job-folder).
2. **Set the page and the code.** **Settings > Page Properties** and **Settings > Translation Settings**, then **OK**. [Output](output-and-embossing.md#set-the-page-size-and-cells) and [Translation](translation-and-editing.md#choose-the-braille-standard).
3. **Open the source.** **File > Open** (`Ctrl+O`). [Open and import](open-and-import.md).
4. **Check the structure.** Look at the Style View and Breadcrumbs. Fix wrong styles. [Emphasis and styles](emphasis-and-styles.md).
5. **Add what the source needs.** Emphasis, math, tables, images, notes. [Math](math.md), [Tables, images, and notes](tables-images-notes.md).
6. **Do page features last.** Running head, page numbers, volumes, TOC, T-pages. [Page control](page-control.md), [Volumes, TOC, and T-pages](volumes-toc-tpages.md).
7. **Proofread.** One kind of error per pass, in the Braille Preview (`Alt+Home`). [Proofreading](proofreading.md).
8. **Export and test.** **File > Export > Save BRF/PEF**, open the BRF, then emboss one test page. [Output](output-and-embossing.md#export-a-brf-or-pef).

For typical whole jobs, see [Job recipes](job-recipes.md).

## How a task is written

Every task has the same parts, so you can scan for the one you need.

- **When** tells you if this is the right task. It is left out when the title says it all.
- **Steps** are numbered, in the order to do them. A menu path is written **Menu > Item**. A shortcut follows in brackets, for example **Edit > Find and Replace** (`Ctrl+F`).
- **Check** is how to tell it worked. Do this before moving on.
- **Watch out** lists the mistakes that cost the most time.

Where a task is about a decision, such as which table type to use, the answer is a short rule or table. The reasoning behind each rule is in the [BrailleBlaster Training](https://github.com/mrhunsaker/BrailleBlaster_Training/tree/main) course, which is linked at the foot of each chapter.

## Conventions

- Menu names are the ones in the BrailleBlaster menu bar: **File, Edit, Navigate, Tools, View, Settings, Emphasis, Styles, Insert, Math, Window, Help**. Every menu path can be reached by keyboard. See [Accessibility and keyboard use](accessibility.md).
- `Ctrl+Shift+B` means hold `Ctrl` and `Shift`, then press `B`.
- **Print View** is where you edit. **Braille View** and **Style View** are where you check. **Braille Preview** shows the finished pages.
- "BRF" is the embosser-ready braille file. "BBZ" is BrailleBlaster's own saved document. See [Reference tables](reference-tables.md#file-types).
- A warning marked **Debug menu** means the tool is hidden by default and experimental in 3.x. Use it, and proofread everything it makes.

## Which version does this cover

The procedures follow the BrailleBlaster 3.x User Guide, updated for **3.3**. Menu names and tool locations can change between releases. Check yours with **Help > About BrailleBlaster**. If a menu item has moved, press `F1` for the BrailleBlaster User Guide and search for the new location.

What changed in 3.3, and where it is covered here:

- The **Contraction Relaxer** moved to **Settings > Translation Settings**. See [translation](translation-and-editing.md#relax-contractions-for-a-learner).
- **Six Key Mode** works in the Table Editor too (`Alt+X`), as one shared setting. See [tables](tables-images-notes.md#type-braille-into-a-table-cell).
- **`brailleblaster-cli`** converts files without opening a window. See [output](output-and-embossing.md#convert-files-from-the-command-line).
- **BBZ** is the default save format, and up to 10 documents can be open. See [interface and files](interface-and-files.md#work-with-several-documents).
- **ASCII Math spacing**: spaces now only separate symbols. See [math](math.md#build-an-equation-in-the-ascii-math-hub).

## How far to trust this manual

The procedures were taken from the Training course, which in turn follows the BrailleBlaster User Guide and the program's source. They have not all been run in a live copy of BrailleBlaster with a screen reader. The [Verification status](verification.md) page says what is confirmed and what to test before you rely on it, especially the Debug-menu tools.

This manual describes **how to operate BrailleBlaster**. It does not replace *Braille Formats 2016*, the UEB rules, or your agency's style sheet. Where a rule decides a choice, the task says so and names the section.
