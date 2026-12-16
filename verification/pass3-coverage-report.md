# Pass 3: coverage gaps

## Method

1. Listed every section heading of the BrailleBlaster 3.3 User Guide (180) and tested 101 topics against the Manual. All 101 are present. Presence does not prove depth, so the largest sections (tables, page numbers, Braille Preview, saving, Go To Page) were also compared line by line.
2. Read APH's Download, System Requirements and FAQ pages for what the guide does not cover: installing, starting, updating, licensing and getting help.
3. Mined the Training sources not yet used (Pandoc cookbook and setup page) for task-shaped content.

## Added

| What | Source |
| --- | --- |
| Install, start, update and get-help chapter (5 tasks) | APH Download, System Requirements, FAQ; 3.3 guide Help section |
| Convert a file with Pandoc | Training Pandoc cookbook, with the outdated `.xht` rename advice left out |
| What this manual does not cover | All of the above |
| Double Spaced caution, Six Key caution, retranslation, EPUB3 and `.xht`, sample NIMAS file, Next and Previous in the Braille Preview, Go To button | APH FAQ; 3.3 guide |
| Six glossary terms | 3.3 guide |

## Found and not fixed

- **Image Describer.** The FAQ says it exists. The 3.3 guide does not describe it, and the Training only points to the older guide. Listed as not covered. Test F4.
- **Volume Manager, TOC Builder and T-Page Generator.** Their steps come from the older January 2021 guide. APH's website still lists splitting books into volumes. The chapter now says so. They need a live test (A5).
- **Java version.** The requirements page says 15 or higher. The 3.3 command-line guide says 25 or later. The Manual uses 25 and says why.

## Not done

- Training lessons 37 (XML), 38 (DTBook) and 43 (formats crosswalk) were not turned into tasks. They are reference reading for people who inspect source files, and the Manual's "Open general XML" and "Inspect a source file" tasks already cover what a job needs.
- Mac and Linux differences are not covered, and the scope page says so. There is no source for them in the 3.3 guide.
- A real gap analysis needs real users. The best test is to ask transcribers what they looked for and could not find.
