# Emphasis, styles, headings, and lists

Emphasis works on **characters**. Styles work on **whole blocks**. You never set margins by typing numbers or spaces. You choose what the text *is*, and BrailleBlaster applies the right margins from *Braille Formats 2016*.

**Tasks in this chapter**

- [Apply bold, italic, underline, or script](#apply-bold-italic-underline-or-script)
- [Apply a transcriber-defined typeform](#apply-a-transcriber-defined-typeform)
- [Remove emphasis](#remove-emphasis)
- [Decide whether to keep print emphasis](#decide-whether-to-keep-print-emphasis)
- [Apply a style](#apply-a-style)
- [Use a style loadout](#use-a-style-loadout)
- [Remove a container style](#remove-a-container-style)
- [Change the number of style levels](#change-the-number-of-style-levels)
- [Apply heading levels](#apply-heading-levels)
- [Apply list styles](#apply-list-styles)
- [Format a box, poem, or play](#format-a-box-poem-or-play)
- [Format a glossary or index](#format-a-glossary-or-index)

## Apply bold, italic, underline, or script

1. In the **Print View**, select the exact text: a character, word or passage.
2. Apply the emphasis in any one of three ways:
   - the shortcut: `Ctrl+B` bold, `Ctrl+I` italic, `Ctrl+U` underline, `Alt+Shift+S` script;
   - the matching button on the Emphasis toolbar;
   - the **Emphasis** menu.
3. Check the Braille View for the typeform indicators around the text.

**Check:** the indicators start and stop exactly where the emphasis does. Neighbouring text is unchanged.

**Watch out:**

- You cannot press `Ctrl+B` and start typing bold. Type the text, **select it**, then apply the emphasis.
- Select exactly the emphasised text. One extra character makes emphasis leak into the next word.
- BrailleBlaster chooses the symbol, word or passage indicator and adds terminators for you. See [Know the three indicator levels](#know-the-three-indicator-levels).

## Apply a transcriber-defined typeform

**When:** print uses something braille has no symbol for, such as colour, highlighting or double underlining, and the meaning matters.

1. Select the text.
2. Press `Shift+Alt+1` to `Shift+Alt+5` for typeform 1 to 5, or choose it from the **Emphasis** menu.
3. Assign typeforms in order of first appearance, and keep the same one for the same feature throughout.
4. Explain each one on the Special Symbols page or in a Transcriber's Note. See [Use the T-Page Generator](volumes-toc-tpages.md#use-the-t-page-generator).

## Remove emphasis

| To remove | Do this |
| --- | --- |
| One emphasis | Select the same text and apply the same emphasis again. It toggles off. |
| Everything in a selection | **Emphasis > Remove Emphasis from Section** (`Ctrl+Shift+R`) |
| Emphasis on every heading | **Emphasis > Remove All Emphasis from Headings** |
| Emphasis on list markers | **Emphasis > Remove All Emphasis from List Prefixes** |
| Emphasis on glossary or index entry words | **Emphasis > Remove Emphasis from Alphabetic Reference Entry Words** |

**Watch out:** save first before any bulk removal tool. The entry-word tool works only on sections that already have a Glossary or Index style. Re-add emphasis by hand where it is needed, such as a foreign word or a book title.

## Decide whether to keep print emphasis

Ask: **does this emphasis carry information the reader needs, or is it decoration?**

| Situation | Decision |
| --- | --- |
| A defined term, a title in running text, a foreign word, a stressed word | **Keep** |
| Colour or highlighting the teacher refers to ("everything in blue is on the test") | **Keep** as a transcriber-defined typeform |
| Bold on every heading | **Ignore.** The heading style already says it. |
| Bold or italic on a title that is a complete heading | **Ignore.** If the title is mentioned later in running text, keep it there. |
| A whole spelling or vocabulary list in italics | **Ignore.** Nothing is distinguished. |
| A decorative treatment, such as an italic dedication or a highlighted paragraph with no stated purpose | **Ignore** |
| Emphasis only on part of a heading | **Keep** that part |
| Glossary or index entry words | **Ignore** unless needed for distinction |
| Bold plus italic together | Often one is enough. Keep what adds distinction. |
| Struck-through text that matters, as in a word-building exercise | **Keep** as a transcriber-defined typeform, with a note |

Rules: *Braille Formats 2016* Sec. 5.3 (when emphasis may be ignored) and Sec. 5.4 (when to keep it).

## Know the three indicator levels

BrailleBlaster chooses these. You only need to know what to expect when you read the Braille View.

| Emphasised text | Indicator |
| --- | --- |
| One letter or digit | Symbol indicator |
| One word, or a symbols-sequence such as `8X4 22Q`, or part of a word | Word indicator |
| Exactly two words in a row | A word indicator before **each** word |
| Three or more words in a row | Passage indicator, with a terminator |

## Apply a style

1. Place the cursor in the element, or select a run of elements.
2. Choose the style from the **Styles** menu or its button on the Styles toolbar.
3. Check the Style View or Breadcrumbs.

**Repeat the last style:** put the cursor in the next element and press `Ctrl+R` (**Styles > Repeat Last Style**). This is the fast way to format a long run of similar material, such as a glossary or a set of problems.

**Watch out:**

- If the margins look wrong, do not fix them with spaces. Check Breadcrumbs for the style that is really applied, then look it up in the style specification tables in **Appendix A of the User Guide** (`F1`).
- Style names are the same in many places but behave a little differently by context.

## Use a style loadout

There are not enough shortcut keys for every style, so styles are grouped into loadouts.

1. Press `Ctrl+Shift` plus the loadout's letter.
2. Press `Alt+1` to `Alt+8` to apply that level in the loadout.

| Loadout | Keys | Loadout | Keys |
| --- | --- | --- | --- |
| Basic | `Ctrl+Shift+B` | Exercise Material | `Ctrl+Shift+E` |
| Heading | `Ctrl+Shift+H` | Caption | `Ctrl+Shift+C` |
| Lists | `Ctrl+Shift+L` | Notes | `Ctrl+Shift+N` |
| Poetry | `Ctrl+Shift+P` | Numeric | `Ctrl+Shift+U` |
| Plays | `Ctrl+Shift+A` | Miscellaneous | `Ctrl+Shift+0` |
| Glossary | `Ctrl+Shift+G` | | |
| Index | `Ctrl+Shift+I` | | |

**Watch out:** the 3.3 User Guide lists `0` for Miscellaneous. Earlier editions of the Training course listed `M`. Try `0` first and confirm on your build. The exact style that each `Alt+number` gives is not listed in the sources used for this manual, so read the style name in the Style View after you apply it.

## Remove a container style

**When:** a list, box, poem stanza or prose wrapper covers the wrong text, and you want it gone.

There is no Unwrap command. Do it this way:

1. Turn on Breadcrumbs: **View > Toggle Views > Breadcrumbs**.
2. Click in the element. Click the **CONTAINER** button for it in Breadcrumbs. Everything inside the container is highlighted.
3. With it all still highlighted, go to **Styles** and apply **Body Text**.

**Check:** the wrapper is gone and the text has Body Text margins (3-1).

**Watch out:** if Breadcrumbs shows no **CONTAINER** entry, the text is not inside a container. Apply the style you want directly. To fix a container that covers too little, do the steps above, then reapply the container style to the whole run.

## Change the number of style levels

**When:** a heavily nested list or heading set runs out of levels.

1. Go to **Styles > Configure > Style Levels**.
2. Choose the number of levels. Five are shown by default and up to eight are supported.

## Apply heading levels

*Braille Formats 2016* has exactly **three** block heading formats, always in this order:

| Format | Placement | Blank lines |
| --- | --- | --- |
| **Centered** | Centered on the line | One before and one after |
| **Cell 5** | Blocked at cell 5 | One before, usually none after |
| **Cell 7** | Blocked at cell 7 | One before, but none if it directly follows a Cell 5 heading |

A Cell 7 heading is always the bottom level. No heading can follow it to show a lower level.

**Map print levels to braille levels.** These are defensible mappings, not the only ones. Your agency style sheet decides, and you should record the choice.

| Print has | Map to |
| --- | --- |
| 3 levels | Centered, Cell 5, Cell 7 |
| 4 levels | Top two as Centered. Then Cell 5, then Cell 7. |
| 5 or 6 levels | For example: levels 1 and 2 Centered, level 3 Cell 5, level 4 Cell 7. Levels 5 and 6 become paragraph (run-in) headings that lead the paragraph beneath them. |

Shallow levels such as title, part, unit and chapter move up into Centered. Rule: *Braille Formats 2016* Sec. 4.2.1.

**Steps**

1. Decide the mapping for the whole document first. Write it in a Style Map. See [Job aids](job-management.md#keep-records).
2. Place the cursor in the heading text.
3. Press `Ctrl+Shift+H` for the Heading loadout, then `Alt+1` to `Alt+8` for the level. Or choose the heading style from **Styles**.
4. Check the Style View. Move through the headings with `Ctrl+Down` to confirm the order.
5. Apply the same mapping everywhere.

**Check:** every heading shows the style you mapped, and the hierarchy reads in order.

**Watch out:**

- Imported documents turn heading levels 3 to 6 into Cell 7 headings, so four or more print levels need your decision.
- Remove print bold from headings. See [Remove emphasis](#remove-emphasis).
- A heading stranded at the bottom of a page: use **Keep With Next**. See [Keep elements together](page-control.md#keep-elements-together).
- A **paragraph heading** is an emphasised word or phrase that starts a paragraph on the same line. Follow print for emphasis and capitals, and add none.

## Apply list styles

1. Count how many levels the list reaches. All items in one section that has sublevels form **one** nested list, even items with no subitems.
2. Select the list.
3. Press `Ctrl+Shift+L` for the Lists loadout, then `Alt+1` to `Alt+8` for each level. Or use **Styles** and choose the list style.
4. Apply level by level, or apply one level and use `Ctrl+R` to repeat.
5. Check the margins and runovers in the Braille View.

**Margins:** first line is the numbers before the hyphen, runover is the one after.

| List depth | Level 1 | Level 2 | Level 3 | Level 4 | Level 5 |
| --- | --- | --- | --- | --- | --- |
| 1 level | 1-3 | | | | |
| 2 levels | 1-5 | 3-5 | | | |
| 3 levels | 1-7 | 3-7 | 5-7 | | |
| 4 levels | 1-9 | 3-9 | 5-9 | 7-9 | |
| 5 levels | 1-11 | 3-11 | 5-11 | 7-11 | 9-11 |

The pattern: level *k* starts in cell 2k − 1, and **every** level's runover is cell 2n + 1, where *n* is the deepest level. The formula goes to 8 levels (1-17 to 15-17).

**Watch out:**

- A simple list is normally preceded and followed by a blank line, except directly after a Cell 5 or Cell 7 heading.
- Nested lists always go in a single column, even if print showed columns.
- Roman-numeral and letter outlines use the same nested-list rule.
- If it is really **one sentence broken across lines**, join it and use Body Text. It is not a list.
- A list with more than five levels needs [more style levels](#change-the-number-of-style-levels).

## Format a box, poem, or play

1. Select all of the material: the whole box, every line of the script, the whole stanza.
2. Go to **Styles** and choose the style: **Box** or **Full Box**, a **Play** style, or **Poetic Stanza**. The toolbar button does the same.
3. Check Breadcrumbs. The **CONTAINER** must wrap the full extent of the material.
4. If the result looks wrong, look up the style in Appendix A of the User Guide. Do not adjust with spaces.

**When to use which:**

- **Box:** only for a real call-out set off in print where the reader needs to know. Not for a decorative border.
- **Poem:** when line breaks are the content. Use a poetry style, not Body Text.
- **Play:** speakers and stage directions must be distinguishable in the braille.

For numbered lines in a poem, see [Add line numbers](page-control.md#add-line-numbers).

## Format a glossary or index

Glossary and Index styles are named by the number of levels, then a letter for the level. They have the same margins.

| Style | Margins |
| --- | --- |
| Glossary 1 | 1-3 |
| Glossary 2a, 2b | 1-5, 3-5 |
| Glossary 5d, 5e | 7-11, 9-11 |

For a reference with *N* levels, level *k* (a is 1) starts in cell 2(k − 1) + 1, and every runover is cell 2N + 1. The Index styles match.

1. Select the entries.
2. Open **Styles** and choose **Glossary Styles** or **Index Styles**.
3. Choose the submenu for the number of levels, then the style for the level.
4. Check the margins in the Braille View.
5. Remove entry-word emphasis if print used bold. See [Remove emphasis](#remove-emphasis).
6. Add guide words **last**, after every change that could move text.

> [!WARNING]
> **Debug menu.** The Alphabetic Reference tools (Identify Guide Word, Edit Guide Word, Add/Remove Uncontracted Glossary Items) are hidden, undocumented in the 3.x guide, and experimental. See [Show the Debug menu](interface-and-files.md#show-the-debug-menu). Proofread every page they touch. The styles and the emphasis-removal tool are documented and safe.

Further reading: Training [Lesson 3](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/03-typeface-emphasis.md), [4](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/04-layout-styles.md), [5](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/05-heading-levels.md), [6](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/06-list-formatting.md), [18](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/18-advanced-formatting.md), [31](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/31-glossaries-and-indexes.md).
