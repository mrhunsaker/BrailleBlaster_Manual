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

**When:** before you transcribe. Setting it first avoids reflow.

1. Go to **Settings > Page Properties**.
2. Set **Page Size** to match your braille paper.
3. Set **Lines Per Page** and **Cells Per Line**.
4. Set the four margins, in inches, cells or lines.
5. Set **Interpoint** to Yes or No to match embosser and paper.
6. Select **OK** for this document, or **Make Default** for all future documents.

**Defaults from the guide:** 11.5 by 11 inches, margins 0.5 top and bottom, 1.25 left, 0.48 right. That gives about 40 cells by 25 lines. Read the real numbers from this dialog, and use the arithmetic only as a sanity check.

**Check:** the Braille Preview shows the cells per line and lines per page you intended.

## Estimate size and volumes

Never guess the pages-per-print-page ratio. Measure it.

1. Set up the page properties and embosser exactly as the final job will be.
2. Transcribe **five typical** print pages, not the easiest five.
3. Divide braille pages by print pages. Five print pages that gave 14 braille pages is a ratio of 2.8.
4. **Braille pages** = print pages × ratio, rounded up, plus front-matter pages (title, Special Symbols, Transcriber's Notes, TOC, blank facing pages).
5. **Sheets** = braille pages for single-sided, or braille pages ÷ 2 rounded up for interpoint.
6. **Volumes** = sheets ÷ sheets per volume, rounded up.

## Add an embosser

1. Go to **Settings > Embosser Settings** and choose to add a profile.
2. Give it a **Name** you will recognise. Include the room or purpose, such as "Room 2 - Index Everest - Drafts".
3. Choose the **Embosser Device**, as your computer sees it.
4. Choose the **Embosser Manufacturer** and model. If unknown or unlisted, choose **Generic** and then:
   - **Text only:** the embosser itself holds page size, margins and interpoint.
   - **Text with margins:** BrailleBlaster adds the margin spacing as extra characters.
   - **Graphics Embosser:** for tactile-graphics embossers. Currently ViewPlus only, and in beta.
5. Select **OK**.

Built-in support covers APH PixBlaster and PageBlaster, ViewPlus, IRIE, Index Braille, Enabling Technologies, and Braillo.

**Advanced tab** (Generic profiles): Add margins, Pad page, Form feed on full page, End of line, End of page, Header, Footer. Leave these at defaults unless support tells you otherwise. The guide recommends **Add margins** false, with margins set on the embosser, and **Pad page** false for most embossers. Byte fields accept escapes: `\\`, `\r`, `\n`, `\t`, `\f`, and `\x` plus two hex digits.

## Emboss a document

1. Go to **File > Emboss** (`Ctrl+E`).
2. Choose the embosser profile, number of copies and page range.
3. Select **OK**. **Manage Embossers** in the dialog edits profiles on the spot.

**Watch out:** **File > Print** sends the **Print View** to an ordinary printer. **File > Emboss** sends the braille. Do a test page before a long job.

## Run a pre-flight check

Before every job:

1. Right paper loaded, right way up, square.
2. Profile selected for this embosser and this paper.
3. Interpoint setting matches the document, on the embosser and in Page Properties.
4. Page Properties match the paper.
5. Emboss the first page as a test. Check margins and the first line.
6. Then the full job.

**Paper and care:** use paper the manufacturer approves. Store it flat, cool and dry. Let it reach room temperature before loading. Never reuse an embossed sheet except as a test. Follow the manufacturer's manual for cleaning and service. Never open a powered embosser, bypass an interlock or touch the embossing head.

## Export a BRF or PEF

1. Go to **File > Export > Save BRF/PEF**.
2. Choose a name and location. Use a versioned name, with no student name in it.
3. Save. A PEF holds all volumes.
4. Open the saved file with **File > Open**. It opens read-only in the Braille Preview. Read it.

**Watch out:** if you fix a BRF in another program, the fix is lost the next time the document is exported. Always fix the BBZ and export again.

## Convert files from the command line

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

- The input can be any type BrailleBlaster opens, and is never changed.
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

## Make an eBraille file

eBraille is a reflowable format for refreshable braille displays. It does not replace BRF or embossed braille. BrailleBlaster's exporter is **experimental**, so treat the result as a draft.

1. Show the Debug menu with ``Ctrl+Shift+` ``.
2. Go to **File > Export > Export to eBraille** and choose a file name. It writes a `.ebrl` file.
3. To try the command line, run `brailleblaster-cli export --help`. If it lists `ebraille`, use `brailleblaster-cli export ebraille <input> <output>`. If not, use the menu.
4. Inspect the result and test it on the reading device before relying on it.

The 3.3 User Guide lists only `brf` and `pef`, so the `ebraille` command is **unverified for 3.3**. The package holds `mimetype`, `package.opf`, `META-INF/container.xml`, `index.html`, `ebraille/document0.html` and `ebraille/css/default.css`.

## Fix bad embosser output

If braille comes out wrong, check in this order, cheapest first.

1. **The document.** If the Braille Preview looks wrong, the problem is the document: page properties, styles.
2. **The profile and settings.** If the preview is right but the paper is wrong, check the manufacturer and model in the profile against the real device. Try **Generic Text only** as a test, with the embosser's own settings in charge. Change Advanced options last.
3. **The hardware.** Paper, head, mechanism. Stop and call for service if the cause is in the hardware.

| Symptom | Check, in order |
| --- | --- |
| Nothing embosses | Power and cable. Right profile and port. Job reached the embosser. Embosser online and ready. |
| Lines wrap in the wrong place | Braille Preview. Cells per line. Embosser margins and paper size. Add margins. |
| Page breaks too early or late, first line pushed down | Page Properties against paper. Pad page and Form feed settings. |
| Text off the paper | Page size against real paper. Interpoint setting. |
| Wrong layout | **Settings > Page Properties** before transcribing. |

Keep a maintenance log of every service, jam, paper change and update. Recheck every profile after a driver or firmware update.

Further reading: Training [Lesson 13](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/13-paper-size-and-embossers.md), [19](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/19-ebraille.md), [45](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/45-page-geometry-and-volume-sizing.md), [50](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/50-embosser-operation-and-maintenance.md), and the [Command-Line Reference](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/reference/command-line.md).
