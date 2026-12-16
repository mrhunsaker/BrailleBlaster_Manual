# Messages and what they mean

Find the words you see on screen, and go to the task that fixes it. The messages are quoted from the 3.3 User Guide and its command-line appendix. For behaviour with no message, such as a dimmed control, see [Troubleshooting](troubleshooting.md).

**Messages**

- [Table Editor and tables](#table-editor-and-tables)
- [Images](#images)
- [Find and Replace](#find-and-replace)
- [Opening and saving files](#opening-and-saving-files)
- [Styles](#styles)
- [Page numbers](#page-numbers)
- [Command line](#command-line)
- [Errors and exceptions](#errors-and-exceptions)

## Table Editor and tables

- **"Cursor is not on table."** The cursor is outside a table, so the Table Editor will not open. Put the cursor inside the table text. See [Edit, reformat, or delete a table](tables-images-notes.md#edit-reformat-or-delete-a-table).
- **"Reformatting a table will convert the table formatting to plain text. Are you sure you want to continue?"** This is the warning before **Actions > Reformat Table**. Choose **Yes** to go on or **No** to cancel. See [Edit, reformat, or delete a table](tables-images-notes.md#edit-reformat-or-delete-a-table).
- **"Print format is changed. Row headings are blocked in cell 5; column headings begin in cell 1. All headings are repeated for clarity. A colon separates headings from table entries."** This is the default Transcriber's Note for a Listed table. Edit it if your job needs different wording. See [Set table options and notes](tables-images-notes.md#set-table-options-and-notes).
- **"Table changes as follows:"** This is the default note for a Stairstep table. See [Set table options and notes](tables-images-notes.md#set-table-options-and-notes).

## Images

- **"Please provide a number of lines, an image path, and alt text to insert an image placeholder."** One of the three required fields is empty. See [Reserve space for a graphic](tables-images-notes.md#reserve-space-for-a-graphic).
- **"No image selected"** You have not chosen an image file yet. See [Reserve space for a graphic](tables-images-notes.md#reserve-space-for-a-graphic).

## Find and Replace

- **"Word Not Found"** Nothing matches your search. Check the spelling, **Match Case**, **Whole Word** and **Direction**. See [Find and replace text](translation-and-editing.md#find-and-replace-text).
- **"Choose Replace With text or formatting!"** Find is empty and Replace With has no text or formatting, so there is nothing to do. See [Replace formatting](translation-and-editing.md#replace-formatting).
- **A message when you use Replace on text in a table.** Replace and Replace All never change table text. See [Find and replace text](translation-and-editing.md#find-and-replace-text).

## Opening and saving files

- **"File converted"** BrailleBlaster has converted a file from an earlier version. It tells you which version made the file and how many items were added as Body Text. See [Open a file from an earlier BrailleBlaster](open-and-import.md#open-a-file-from-an-earlier-brailleblaster).
- **"*name* (converted).bbz"** This is the name offered the first time you save a converted file. Keep it to keep your original. See [Open a file from an earlier BrailleBlaster](open-and-import.md#open-a-file-from-an-earlier-brailleblaster).
- **"File unavailable"** A **File > Recent Document** entry points to a file that was moved, renamed or deleted. See [Work with several documents](interface-and-files.md#work-with-several-documents).
- **"Page break before"** This is a Word paragraph setting. BrailleBlaster turns it into a braille page break. See [Open a Word or ODT file](open-and-import.md#open-a-word-or-odt-file).

- **A tab labelled "New Document."** A new document that has not been saved yet. See [Work with several documents](interface-and-files.md#work-with-several-documents).

## Styles

- **"How many levels of nesting?"** The Style Loadouts window is asking how deep the list or poem goes. See [Use a style loadout](emphasis-and-styles.md#use-a-style-loadout).
- **A pop-up saying there is no style to repeat.** You pressed `Ctrl+R` before applying any style. See [Apply a style](emphasis-and-styles.md#apply-a-style).
- **Unwrap Element is grayed out.** Not every container can be unwrapped. See [Remove a container style](emphasis-and-styles.md#remove-a-container-style).

## Page numbers

- **"Change Previous Print Page Indicator from [X]", "Change Print Page Number from [X]", "Change Braille Page Number from [X]"** These are entries in the Page Change List. See [Review page-number changes](page-control.md#review-page-number-changes).
- **"Bookmark ID:" in the status bar** The cursor is in a bookmarked element. See [Use bookmarks](interface-and-files.md#use-bookmarks).

## Command line

- **"command not found"** The launcher's folder is not on your `PATH`. Use the full path. See [Convert files from the command line](output-and-embossing.md#convert-files-from-the-command-line).
- **"Start BrailleBlaster once and accept the licence before exporting from the command line."** The licence has never been accepted, so nothing was converted. See [Start BrailleBlaster on Windows](install-and-help.md#start-brailleblaster-on-windows).
- **"No Braille profile of '...' exists."** The profile name is misspelled or not in capitals. See [Convert files from the command line](output-and-embossing.md#convert-files-from-the-command-line).
- **The "Unable to Open File" window, starting with "Failed to open file".** The file named after `brailleblaster-cli` could not be found or read. **Continue** starts a blank document and **Exit** closes. See [Convert files from the command line](output-and-embossing.md#convert-files-from-the-command-line).
- **Exit code 1 or 2.** `1` means the file could not be opened or converted, the profile was not found, or the licence was not accepted. `2` means the command was typed incorrectly. See [Convert files from the command line](output-and-embossing.md#convert-files-from-the-command-line).

## Errors and exceptions

- **An exception pop-up with Send Report and Don't Send Report.** Select **Send Report** so APH can fix it. See [Report a program error](proofreading.md#report-a-program-error).
- **Documents will not open after an update.** An update conflict is the likely cause. See [Update BrailleBlaster](install-and-help.md#update-brailleblaster).

Report a problem with this page: [open a GitHub issue form for this page](https://github.com/mrhunsaker/BrailleBlaster_Manual/issues/new?title=Problem%20on%20page%3A%20Messages%20and%20what%20they%20mean&body=Page%3A%20messages.md%0ATask%20or%20section%3A%0ABrailleBlaster%20version%20%28Help%20%3E%20About%29%3A%0AWhat%20I%20expected%3A%0AWhat%20happened%3A%0A%0ADo%20not%20include%20student%20information.). It opens outside this manual. Do not put student information in it.
