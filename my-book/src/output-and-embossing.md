# Page setup, output, and embossing

**Tasks in this chapter**

- [Set the page size and cells](#set-the-page-size-and-cells)
- [Estimate size and volumes](#estimate-size-and-volumes)
- [Add an embosser](#add-an-embosser)
- [Emboss a document](#emboss-a-document)
- [Run a pre-flight check](#run-a-pre-flight-check)
- [Export a BRF or PEF](#export-a-brf-or-pef)
- [Convert files from the command line](#convert-files-from-the-command-line)
- [Make an eBraille file](#make-an-ebraille-file)
- [Fix bad embosser output](#fix-bad-embosser-output)

## Set the page size and cells

**Also called:** paper size, margins, cells per line, lines per page, interpoint, double sided embossing, two-sided braille, single-sided

**When:** before you transcribe. Setting it first avoids reflow.

1. Go to **Settings > Page Properties**.
2. Set **Page Size** to match your braille paper.
3. Set **Lines Per Page** and **Cells Per Line**.
4. Set the four margins, in inches, cells or lines.
5. Set **Interpoint** to Yes or No. Yes embosses on both sides of the page. No embosses single-sided. Match it to the paper and the embosser.
6. Select **OK** for this document, or **Make Default** for all future documents.

**Defaults in the guide:** 11.5 by 11 inches, margins 0.5 top and bottom, 1.25 left, 0.48 right. The guide gives sizes and margins only, and does not state cells per line or lines per page. Read those from the Braille Preview.

**Check:** the Braille Preview shows the cells per line and lines per page you intended. Margins can be shown in inches, cells or lines.

**Watch out:** changing the page size, cells or lines after you have formatted moves where lines and pages break. Set the page first, then recheck page features.

**Related:** [Estimate size and volumes](output-and-embossing.md#estimate-size-and-volumes), [Add an embosser](output-and-embossing.md#add-an-embosser), [Emboss a document](output-and-embossing.md#emboss-a-document), [Run a pre-flight check](output-and-embossing.md#run-a-pre-flight-check), [Fix bad embosser output](output-and-embossing.md#fix-bad-embosser-output)

## Estimate size and volumes

Never guess the pages-per-print-page ratio. Measure it.

1. Set up the page properties and embosser exactly as the final job will be.
2. Transcribe **five typical** print pages, not the easiest five.
3. Divide braille pages by print pages. Five print pages that gave 14 braille pages is a ratio of 2.8.
4. **Braille pages** = print pages × ratio, rounded up, plus front-matter pages (title, Special Symbols, Transcriber's Notes, TOC, blank facing pages).
5. **Sheets** = braille pages for single-sided, or braille pages ÷ 2 rounded up for interpoint.
6. **Volumes** = sheets ÷ sheets per volume, rounded up.

**Done when:** you have a page count, a sheet count and a volume count from a measured ratio.

**Watch out:** do not guess the pages-per-print-page ratio. Measure five typical pages.

**Related:** [Set the page size and cells](output-and-embossing.md#set-the-page-size-and-cells), [Add an embosser](output-and-embossing.md#add-an-embosser), [Emboss a document](output-and-embossing.md#emboss-a-document), [Run a pre-flight check](output-and-embossing.md#run-a-pre-flight-check), [Fix bad embosser output](output-and-embossing.md#fix-bad-embosser-output)

## Add an embosser

**Also called:** printer profile, embosser settings, ViewPlus, Index, Enabling Technologies, generic embosser

1. Go to **Settings > Embosser Settings** to choose a default embosser, or to add or remove one.
2. Select **Add...** to make a new profile, or select a profile and **Edit...**. The **Edit embosser configuration** window opens.
3. Fill in the fields:
   - **Name:** any length, though BrailleBlaster shows only a limited number of characters. Use a name you will recognise, such as the room and model.
   - **Embosser Device:** choose from the list of all printers and embossers on your computer.
   - **Embosser Manufacturer** and **Embosser Model:** choose from the lists. If you do not know the manufacturer, choose **Generic**.
4. Select **OK**, or **Cancel** to close without saving.

**Manufacturers and models in 3.3:** APH (PixBlaster, PageBlaster); ViewPlus (EmBraille, Columbia, Delta, Premier, Elite, Emprint, SpotDot, Max, Cub, Cub JR); IRIE (Braille Buddy, Braille Sheet 120, Braille Trac 120); Index Braille (Basic-D, Everest-D, BrailleBox, Fanfold); Enabling Technologies (Phoenix, Cyclone, Trident, BookMaker, Braille Express, Thomas, Juliet, ET, Romeo); Braillo (200, 270, 400S, 400SR, 600, 600SR).

**Generic has three models:**

- **Text only:** for a model with no specific driver. BrailleBlaster assumes the page size, margins and interpoint are set on the embosser itself.
- **Text with margins:** the same, but extra spaces are added in the braille to make margins.
- **Graphics Embosser:** for models that emboss graphics. It is in beta. The ViewPlus family supports it.

**Advanced options** appear only for the Generic **Text only** and **Text with margins** models. Leave them at their defaults unless APH support asks you to change them. See [Fix bad embosser output](#fix-bad-embosser-output). Options that take a byte string accept the character itself or an escape: `\\` backslash, `\r` carriage return, `\n` new line, `\t` tab, `\f` form feed, and `\x` plus two hex digits for any byte, such as `\x1b`.

**Check:** the profile appears in **Settings > Embosser Settings** and in the Emboss window.

**Watch out:** choose the exact manufacturer and model. Similar model names can behave very differently.

**Related:** [Set the page size and cells](output-and-embossing.md#set-the-page-size-and-cells), [Estimate size and volumes](output-and-embossing.md#estimate-size-and-volumes), [Emboss a document](output-and-embossing.md#emboss-a-document), [Run a pre-flight check](output-and-embossing.md#run-a-pre-flight-check), [Fix bad embosser output](output-and-embossing.md#fix-bad-embosser-output)

## Emboss a document

**Also called:** print braille, send to the embosser, print braille on my embosser

1. Go to **File > Emboss** (`Ctrl+E`). If you have not embossed in BrailleBlaster before, you are prompted to set up an embosser profile first.
2. Choose the embosser, the number of copies, and the page range: **All**, or a range from 1 to the last page.
3. Select **OK** to emboss, or **Cancel**. **Manage Embossers** in the window opens Embosser Settings.

You can also emboss from the Braille Preview with **File > Emboss** (`Ctrl+E`), including a BRF opened there.

**Check:** the first page comes out with the margins and cell count you set.

**Watch out:** **File > Print** (`Ctrl+P`) sends the **Print View** to an ordinary printer. Embossing sends the **braille**. Printing the braille view is not available. To print, choose a printer in **Select Printer**, use **Find Printer** if yours is not listed, set **Page Range** and **Number of copies**, then select **Print**. Do a test page before a long emboss job.

**Related:** [Set the page size and cells](output-and-embossing.md#set-the-page-size-and-cells), [Estimate size and volumes](output-and-embossing.md#estimate-size-and-volumes), [Add an embosser](output-and-embossing.md#add-an-embosser), [Run a pre-flight check](output-and-embossing.md#run-a-pre-flight-check), [Fix bad embosser output](output-and-embossing.md#fix-bad-embosser-output)

## Run a pre-flight check

Before every job:

1. Right paper loaded, right way up, square.
2. Profile selected for this embosser and this paper.
3. Interpoint setting matches the document, on the embosser and in Page Properties.
4. Page Properties match the paper.
5. Emboss the first page as a test. Check margins and the first line.
6. Then the full job.

**Paper and care:** use paper the manufacturer approves. Store it flat, cool and dry. Let it reach room temperature before loading. Never reuse an embossed sheet except as a test. Follow the manufacturer's manual for cleaning and service. Never open a powered embosser, bypass an interlock or touch the embossing head.

**Done when:** every item is ticked, and the test page is correct.

**Watch out:** never open a powered embosser, bypass an interlock or touch the embossing head. Follow the manufacturer's manual for cleaning and service.

**Related:** [Set the page size and cells](output-and-embossing.md#set-the-page-size-and-cells), [Estimate size and volumes](output-and-embossing.md#estimate-size-and-volumes), [Add an embosser](output-and-embossing.md#add-an-embosser), [Emboss a document](output-and-embossing.md#emboss-a-document), [Fix bad embosser output](output-and-embossing.md#fix-bad-embosser-output)

## Export a BRF or PEF

**Also called:** save a braille file, make a BRF, embosser file, braille ready file

**When:** the braille is finished and you want to save a braille file to emboss, share or send.

1. Go to **File > Export > Save BRF/PEF**.
2. Choose a name and location in the Save window. Use a versioned name, with no student name in it.
3. Save. The 3.3 User Guide says this saves your **entire document as a single BRF or PEF**.
4. Open the saved file with **File > Open**. It opens read-only in the Braille Preview. Read it.

**Check:** the file opens and has the pages you expect.

**Watch out:**

- You cannot edit a BRF or PEF in BrailleBlaster. If you fix a BRF in another program, the fix is lost the next time the document is exported. Fix the BBZ and export again. APH points to **BrailleZephyr**, a free and simple BRF editor, for hand edits to a BRF.
- The command-line guide says a PEF holds **all volumes** of the document, and stores its file name, without the extension, as its title.
- Images attached to [image placeholders](tables-images-notes.md#reserve-space-for-a-graphic) are included in a PEF, in the blank lines left for them.
- The guide does not describe saving one file per volume. If you need that, test what your build does.

**Related:** [Convert files from the command line](output-and-embossing.md#convert-files-from-the-command-line), [Make an eBraille file](output-and-embossing.md#make-an-ebraille-file), [Proofread the saved BRF](proofreading.md#proofread-the-saved-brf)

## Convert files from the command line

**Also called:** batch convert, terminal, command prompt, brailleblaster-cli

Use `brailleblaster-cli` in a terminal. The plain `brailleblaster` launcher starts the desktop program and prints nothing in a Windows terminal.

```text
brailleblaster-cli export brf [--braille-profile <profile>] <input-file> <output-file>
brailleblaster-cli export pef [--braille-profile <profile>] <input-file> <output-file>
brailleblaster-cli --help
brailleblaster-cli export --help
brailleblaster-cli --version
brailleblaster-cli <file>        (opens a file at start-up)
```

**Before the first export:**

1. Start BrailleBlaster normally **once** and accept the license. Until then exports print a message and convert nothing.
2. Be logged in to a desktop. No window appears, but a text-only connection will not work.
3. If you run your own Java, it must be Java 25 or later.

**Facts to know:**

- The input can be any type BrailleBlaster opens, and is never changed. Files from BrailleBlaster 1.x or 2.0 convert too, without the File converted message.
- `brailleblaster-cli -h` or `--help` shows help for the command it follows. `-v` or `--version` shows the version.
- `brailleblaster-cli <file>` starts BrailleBlaster with that file open. If it cannot be opened, an **Unable to Open File** window offers **Continue** (a blank document) or **Exit** (exit code 1).
- An existing output file with the same name is **replaced without warning**.
- It uses the translation and page settings saved in the document, or your defaults.
- `--braille-profile` sets the translation for that one conversion. Type the profile in capitals. See [Reference tables](reference-tables.md#braille-standards-and-profile-names).
- Success prints **nothing**. Exit code `0` is success, `1` is a file, profile or license problem, `2` is a mistyped command.
- A PEF stores its file name, without the extension, as its title. Keep student names out of it.
- There is no profile for a Contraction Relaxer level. Export one file both ways and compare before trusting a batch.

**A safe batch:**

1. Convert copies from the working folder, never your only source.
2. Send output to its own folder with versioned names.
3. Test one file and check its BRF before running the folder.
4. Check the exit code after every file and log failures.
5. Keep student names out of file names and logs.

macOS or Linux:

```bash
mkdir -p 03_output
for f in *.docx; do brailleblaster-cli export brf "$f" "03_output/${f%.docx}.brf" || echo "Failed: $f"; done
```

Windows PowerShell (create `03_output` first):

```powershell
Get-ChildItem *.docx | ForEach-Object { brailleblaster-cli export brf $_.FullName (Join-Path "03_output" ($_.BaseName + ".brf")); if ($LASTEXITCODE -ne 0) { Write-Warning "Failed: $($_.Name)" } }
```

**Errors:** `No Braille profile of '...' exists.` means the profile name is misspelled or not in capitals. "Not found" means the launcher's folder is not on your `PATH`. Use the full path.

**Check:** the output file exists and the exit code is `0`.

**Example:**

- **Do:** run this in a terminal, in the folder that holds the file:

  ```text
  brailleblaster-cli export brf --braille-profile UEB lesson1.docx lesson1.brf
  ```

- **Result:** nothing is printed. `lesson1.brf` exists and the exit code is `0`.
- **A failing case:** with `--braille-profile ueb` in lowercase, you see `No Braille profile of 'ueb' exists.` and the exit code is `1`.
- **If it did not work:** see [Messages and what they mean](messages.md#command-line).

**Watch out:** an existing output file with the same name is replaced without warning.

**Related:** [Export a BRF or PEF](output-and-embossing.md#export-a-brf-or-pef), [Make an eBraille file](output-and-embossing.md#make-an-ebraille-file), [Proofread the saved BRF](proofreading.md#proofread-the-saved-brf)

## Make an eBraille file

**Also called:** ebraille, ebrl, file for a refreshable braille display

eBraille is a reflowable format for refreshable braille displays. It does not replace BRF or embossed braille. BrailleBlaster's exporter is **experimental**, so treat the result as a draft.

1. Show the Debug menu with ``Ctrl+Shift+` ``.
2. Go to **File > Export > Export to eBraille** and choose a file name. It writes a `.ebrl` file.
3. To try the command line, run `brailleblaster-cli export --help`. If it lists `ebraille`, use `brailleblaster-cli export ebraille <input> <output>`. If not, use the menu.
4. Inspect the result and test it on the reading device before relying on it.

The 3.3 User Guide lists only `brf` and `pef`, so the `ebraille` command is **unverified for 3.3**. The package holds `mimetype`, `package.opf`, `META-INF/container.xml`, `index.html`, `ebraille/document0.html` and `ebraille/css/default.css`.

**Check:** the `.ebrl` file exists and opens on the reading device.

**Watch out:** the exporter is experimental. Treat the result as a draft.

**Related:** [Export a BRF or PEF](output-and-embossing.md#export-a-brf-or-pef), [Convert files from the command line](output-and-embossing.md#convert-files-from-the-command-line), [Proofread the saved BRF](proofreading.md#proofread-the-saved-brf)

## Fix bad embosser output

**Also called:** embosser problem, wrong margins, lines wrap, page breaks wrong

If braille comes out wrong, work through these in order. The first check is the cheapest.

1. **The document.** If the Braille Preview looks wrong, the problem is the document: page properties or styles.
2. **Confirm the profile.** In **Settings > Embosser Settings**, check that the manufacturer and model **exactly** match your embosser. Models with similar names can behave very differently.
3. **Try Generic text support.** If your model is not listed, or the specific model does not work, edit the profile and choose **Generic** and **Text only**. Then set the paper size and margins **on the embosser itself**, with the manufacturer's software or the embosser's buttons. See its user guide.
4. **Change the advanced options.** Only if Generic text support did not fix it. The values depend on the embosser.
5. **The hardware.** Paper, head, mechanism. Stop and call for service if the cause is in the hardware.

- **Nothing embosses.** Check, in order: Power and cable. Right profile and device. Embosser online and ready.
- **Lines wrap in the wrong place.** Check, in order: Braille Preview. Cells per line. Embosser margins and paper size. Add margins.
- **Page breaks too early or late, first line pushed down.** Check, in order: Page Properties against paper. Pad page and Form feed settings.
- **Text off the paper.** Check, in order: Page size against real paper. Interpoint setting.
- **Wrong layout.** Check, in order: **Settings > Page Properties** before transcribing.

**Advanced options, as the guide describes them**

- **Add margins:** inserts spaces and new lines to copy the margins. Recommended **false**, with margins set on the embosser.
- **Pad page:** adds a new line for every empty line at the end of a page. For embossers that count lines and ignore form feeds. For most embossers **false**.
- **Form feed on full page:** whether to send the form feed at the end of a full page. For most embossers **false**.
- **End of line:** for most embossers `\r\n`. Some need `\n`.
- **End of page:** for many embossers `\f`. Some differ, see the lists below.
- **Header:** bytes sent before the braille. Usually leave empty.
- **Footer:** bytes sent at the end of the job. Usually empty. Some embossers need a value.

**Recommended values: Enabling Technologies**

| Model | End of line | End of page | Footer |
| --- | --- | --- | --- |
| Phoenix Gold, Phoenix Silver, Cyclone, Trident | `\r\n` | `\r\n\f` | `\x1a` |
| BookMaker, Braille Express, Thomas, Thomas Pro, ET, Juliet Classic, Juliet Pro, Juliet Pro60, Romeo 25, Romeo Pro50 | `\r\n` | `\r\n\f` | none |
| Romeo Attache, Romeo Attache Pro | `\n` | `\n\f` | none |
| Romeo 60, Juliet 120 | `\r\n` | `\f` | `\x1a` |

**Recommended values: Index Braille** (Basic-D V4 and V5, Everest-D V4 and V5, BrailleBox V4 and V5, Fanfold V5): end of line `\r\n`, end of page `\f`, footer `\x1a`.

Keep a maintenance log of every service, jam, paper change and update. Recheck every profile after a driver or firmware update.

**Done when:** a test page from the embosser matches the Braille Preview.

**Watch out:** change one setting at a time and emboss a test page after each. Leave Advanced options alone unless Generic Text only has failed.

**Related:** [Set the page size and cells](output-and-embossing.md#set-the-page-size-and-cells), [Estimate size and volumes](output-and-embossing.md#estimate-size-and-volumes), [Add an embosser](output-and-embossing.md#add-an-embosser), [Emboss a document](output-and-embossing.md#emboss-a-document), [Run a pre-flight check](output-and-embossing.md#run-a-pre-flight-check)

Further reading in the Training course (on GitHub, outside this manual): [Lesson 13, Paper Size and Connecting an Embosser](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/13-paper-size-and-embossers.md), [Lesson 19, The eBraille Format](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/19-ebraille.md), [Lesson 45, Page Geometry and Sizing Volumes](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/45-page-geometry-and-volume-sizing.md), [Lesson 50, Embosser Operation and Maintenance](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/50-embosser-operation-and-maintenance.md), and [Command-Line Reference](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/reference/command-line.md).

Report a problem with this page: [open a GitHub issue form for this page](https://github.com/mrhunsaker/BrailleBlaster_Manual/issues/new?title=Problem%20on%20page%3A%20Page%20setup%2C%20output%2C%20and%20embossing&body=Page%3A%20output-and-embossing.md%0ATask%20or%20section%3A%0ABrailleBlaster%20version%20%28Help%20%3E%20About%29%3A%0AWhat%20I%20expected%3A%0AWhat%20happened%3A%0A%0ADo%20not%20include%20student%20information.). It opens outside this manual. Do not put student information in it.
