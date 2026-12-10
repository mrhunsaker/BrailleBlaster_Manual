# Translation, corrections, and editing tools

**Tasks in this chapter**

- [Choose the translation control](#choose-the-translation-control)
- [Choose the braille standard](#choose-the-braille-standard)
- [Relax contractions for a learner](#relax-contractions-for-a-learner)
- [Change translation for a selection](#change-translation-for-a-selection)
- [Correct a translation](#correct-a-translation)
- [Type braille directly](#type-braille-directly)
- [Find and replace text](#find-and-replace-text)
- [Find and replace by formatting](#find-and-replace-by-formatting)
- [Run the spell check](#run-the-spell-check)

## Choose the translation control

Three controls look alike but work at different levels. Pick by what you need.

| You need | Use | Shortcut |
| --- | --- | --- |
| The whole document in one code or grade | **Settings > Translation Settings > Braille Standard** | None |
| The whole document at a learner's contraction level | **Settings > Translation Settings > Contraction Relaxer** | None |
| Math marked as math | **Math > Toggle Math Translation** | `Ctrl+M` |
| A selected passage with no contractions | **Tools > Change Translation > Uncontracted** | `Ctrl+Shift+T` |
| A selected passage as literal ASCII braille | **Tools > Change Translation > Direct** | `Ctrl+D` |
| One character or word translating wrongly | **Tools > Correct Braille Translation** | `Ctrl+T` |
| To type braille yourself | **Tools > Six Key Mode** | `Alt+X` |

The first four change **this document** only. **Correct Braille Translation** changes how BrailleBlaster translates in the **future**, so it needs more care.

## Choose the braille standard

1. Go to **Settings > Translation Settings**.
2. In **Braille Standard**, choose the code and grade. The default is **UEB** (contracted).
3. If offered, choose the default math table.
4. Select **OK** to apply to this document, **Make Default** to apply to future documents, or **Cancel**.

The choices are UEB, UEB-UNCONTRACTED, UEB-PLUS-NEMETH, UEB-UNCONTRACTED-PLUS-NEMETH, SPANISH-US, SPANISH-US-CONTRACTED, CHEROKEE-PLUS-NEMETH, and the legacy EBAE and EBAE-UNCONTRACTED.

**Watch out:** set this once, at the start. Translation Settings are BrailleBlaster settings, not part of the file. Record the standard beside the file so the next transcriber knows.

## Relax contractions for a learner

**When:** the reader has been taught only some contractions, and the text should use only those.

1. Go to **Settings > Translation Settings**.
2. Set **Braille Standard** to **UEB-UNCONTRACTED**. If the document also has Nemeth math, choose **UEB-UNCONTRACTED-PLUS-NEMETH**.
3. In the **Contraction Relaxer** group, open the **Relax Level** list.
4. Choose the **last unit your learner has been taught**. Each level includes that unit and all the units above it in the list.
5. Optional: select **View Contractions** to see what the level allows. Close that window to come back.
6. Select **OK**. The document is translated again. Check the Braille View.

**The levels, in order:**

| Level | What it adds |
| --- | --- |
| Fully Uncontracted (Grade 1 UEB) | No contractions |
| Unit 2 | Alphabetic wordsigns |
| Unit 3 | Strong contractions *and, for, of, the, with* |
| Unit 5 | Shortform words *ab, ac, af, ag, al, bl, ei, fr, ll* |
| Unit 6 | Strong groupsigns, wordsigns and shortform words *ch, sh, th, wh, ou, st* |
| Unit 7 | Strong groupsigns and shortform words *ar, ed, er, gh, ow, ing* |
| Unit 9 | Dot 5 initial-letter contractions |
| Unit 11 | Two-cell punctuation and shortform words |
| Unit 12 | Initial-letter contractions for dots 4-5 and 4-5-6 |
| Unit 14 | Lower wordsigns *his, was, were, be, in, enough* |
| Unit 15 | Lower groupsigns *be, con, dis, ea, bb, cc, ff, gg, in, en* |
| Unit 17 | Final-letter groupsigns |

Units 4, 8, 10, 13 and 16 are not offered.

**To go back:**

- To fully uncontracted: set **Relax Level** to **Fully Uncontracted (Grade 1 UEB)** and select **OK**.
- To fully contracted: set **Braille Standard** to **UEB** and select **OK**. The Relaxer does not do this.

**Watch out:**

- If the **Relax Level** list is dimmed, the Braille Standard is not an uncontracted one. Change it first.
- The Relaxer covers text contractions, not math.
- The relax level is stored in BrailleBlaster, not in the document. Record the standard, the level and the reason beside the file. Check it at the start of the next job so one learner's level does not follow you into another's.
- The guide does not say whether **Make Default** carries the relax level, or whether a command-line export applies it. Test both before relying on them.
- To keep one passage exact, such as computer code, use [Change translation for a selection](#change-translation-for-a-selection), not the Relaxer.

## Change translation for a selection

1. Select the text, from one word to several pages.
2. Choose **Tools > Change Translation**, use the toolbar button, or right-click and choose **Change Translation**.
3. Choose one:
   - **Uncontracted** (`Ctrl+Shift+T`): grade 1 braille without contractions. It shows green in the Braille View.
   - **Direct** (`Ctrl+D`): the literal ASCII translation, for when you must force a result BrailleBlaster would not otherwise allow. It shows purple in the Print View.

**Use for:** a line of code, a file name, a string that must appear exactly as typed.

## Correct a translation

**When:** a character, a proper noun or a foreign word translates wrongly or not at all.

1. Highlight the character or word in the Print View.
2. Go to **Tools > Correct Braille Translation** (`Ctrl+T`). The print appears in the **Print** box.
3. Choose the kind of correction:
   - **Define New Character:** a character BrailleBlaster did not have.
   - **Correct Character:** a character that translates wrongly.
   - **Correct Word:** a proper noun or foreign word.
4. Choose the **entry method**: **Six Key** or **ASCII**.
5. Type the correct braille in the **Braille** box.
6. Choose **Save Translation Locally** or **Save Translation Globally**, or **Cancel**.

**Review or undo:** in the same window, click **View Corrections**. Select an entry, then **Edit Translation** or **Delete Entry**. Click **Cancel** to leave.

**Watch out:**

- **Save Translation Locally** writes to a file on your computer. **Save Translation Globally** saves it locally **and submits it to APH**, so the word leaves your computer. Never save a student's name globally. Save locally and delete the entry afterward.
- A Unicode character with no braille shows its character in the Print View and its **Unicode name** inside Transcriber's Notes in the Braille View. A correction lets you replace the name with an approved symbol.
- Spell-check first, so you do not "correct" a typing mistake.

## Type braille directly

1. Go to **Tools > Six Key Mode**, or press `Alt+X`.
2. Press the keys for one cell together:

| Key | F | D | S | J | K | L |
| --- | --- | --- | --- | --- | --- | --- |
| Dot | 1 | 2 | 3 | 4 | 5 | 6 |

   For example, `F` alone is dot 1, `F` with `D` is dots 1-2, and `F` with `J` is dots 1-4.
3. Press `Alt+X` again to go back to normal typing.

**Watch out:**

- What you type is braille, so BrailleBlaster does not translate it. What shows in the Print View also shows in the Braille View.
- It is **one shared setting** with the Table Editor. If you leave it on, the next thing you type in the Print View is braille. Check the state before typing.
- If it will not work, the cause is most likely your keyboard. Not every keyboard registers several letters pressed at once.

## Find and replace text

1. Go to **Edit > Find and Replace** (`Ctrl+F`).
2. Type the search text in **Find Text**.
3. Optionally tick **Match Case** and **Whole Word**.
4. Type the new text in **Replace With**.
5. Click **Find** for the next match. Click **Replace** to change it and move on. Click **Replace All** to change every match at once.
6. Click **Close** when done.

`F3` finds the next match and `Shift+F3` the previous, using the last search.

**Watch out:** Replace All is global. Before using it, save a dated copy, run **Find** first to see what it matches, and tick **Whole Word** and **Match Case**. A Replace All without Whole Word can turn *Johnson* into *Jonson*. Ask: can this occur inside another word, does case matter, could it hit headings or page information, is there an exception to leave alone?

## Find and replace by formatting

**When:** the same formatting error is repeated through a long document, such as every bold paragraph that stands in for a heading.

1. Open **Edit > Find and Replace** (`Ctrl+F`).
2. Click **Formatting** to open the panel.
3. Choose a category: **Styles**, **Containers** or **Text Attributes**, then choose the specific item.
4. Click **Add** to attach it to the Find box. To set the replacement formatting, do the same for the Replace box.
5. Click **Close Formatting**. The conditions show under the fields.
6. Run **Find**, **Replace** or **Replace All**. Results are filtered by the formatting as well as by any text.

**Reset:** click **Reset** to clear all formatting conditions and checkboxes. The last searched text stays in the fields.

## Run the spell check

1. Go to **Tools > Spell Check**, or press `F7`.
2. Fix print typos in the source or the Print View.

Do this before you proofread, and before you save a translation correction.

Further reading: Training [Lesson 11](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/11-contraction-relaxer.md), [12](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/12-find-and-replace.md), [28](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/28-editing-the-translation.md).
