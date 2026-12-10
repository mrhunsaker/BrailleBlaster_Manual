# Verification status

**Status: source-reviewed. Live application and screen-reader testing is pending.**

The procedures in this manual were taken from the BrailleBlaster Training course, which follows the BrailleBlaster 3.x User Guide and the program's source. They have not all been run in a live copy of BrailleBlaster with NVDA. A menu path or shortcut in this manual is not proof of how a screen reader announces it.

## Confirmed in the source material

- Menu paths and shortcuts listed on [Shortcuts and menus](shortcuts-and-menus.md).
- The Contraction Relaxer is in **Settings > Translation Settings** in 3.3 and has no shortcut.
- The TOC Builder, Volume Manager, T-Page Generator and Alphabetic Reference tools are in the hidden **Debug** menu in current 3.x.
- A BRF opens read-only in the Braille Preview.
- `brailleblaster-cli` supports `export brf` and `export pef`. An `ebraille` format is **not** listed in the 3.3 guide.

## Test before you rely on it

1. Menu mnemonics (`Alt+F`, `Alt+E`, and so on) on your Windows build, read out by NVDA.
2. The exact style each `Alt+1` to `Alt+8` gives in each loadout. The sources do not list them.
3. The key for the Miscellaneous loadout (`0` in 3.3, `M` in earlier editions).
4. Dialog field order and accessible names for the ASCII Math Hub, Spatial Math Editor, Table Editor, T-Page Generator, TOC Builder, Volume Manager and Page Number Dialog.
5. Whether each Debug-menu tool is present and works in your release.
6. Whether **Make Default** carries a Contraction Relaxer level, and whether a command-line export applies it.
7. File-import results for Word, Markdown, LaTeX and EPUB. These came from running BrailleBlaster's conversion script, not from opening files in the application.
8. NVDA announcements, braille display behaviour and focus order.

## Record a test

For each task you test, note: BrailleBlaster version, Windows build, NVDA version, braille display, the keys you pressed, what NVDA announced, what you expected, what happened, and pass or fail. Use no student-identifying content.

## Report an accessibility problem

If a toolbar button has no accessible name, do not teach it as reliable. Use its menu item, and report it with the exact steps. If a task needs a mouse, say so and give the keyboard route you found.

> [!WARNING]
> Do not describe a procedure as "screen-reader tested" until it has been completed on the named setup and recorded.

## Corrections

Send corrections with the lesson or task, your BrailleBlaster version and operating system, what the manual says, what you saw, and your screen reader if it matters. See the repository's `CONTRIBUTING.md`.
