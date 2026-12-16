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

**Also called:** braille code, UEB, EBAE, Nemeth, Spanish, grade 1, grade 2, contracted

1. Go to **Settings > Translation Settings**.
2. In **Braille Standard**, choose the code and grade. The default is **UEB** (contracted).
3. If offered, choose the default math table.
4. Select **OK** to apply to this document, **Make Default** to apply to future documents, or **Cancel**.

The choices are UEB, UEB-UNCONTRACTED, UEB-PLUS-NEMETH, UEB-UNCONTRACTED-PLUS-NEMETH, SPANISH-US, SPANISH-US-CONTRACTED, CHEROKEE-PLUS-NEMETH, and the legacy EBAE and EBAE-UNCONTRACTED.

**Check:** Translation Settings shows the standard you chose, and the Braille View matches it.

**Watch out:** set this once, at the start. Translation Settings are BrailleBlaster settings, not part of the file. Record the standard beside the file so the next transcriber knows. A BBZ can be translated again into any other available code. A BRF cannot be retranslated, so keep the BBZ.

**Related:** [Relax contractions for a learner](translation-and-editing.md#relax-contractions-for-a-learner), [Change translation for a selection](translation-and-editing.md#change-translation-for-a-selection), [Correct a translation](translation-and-editing.md#correct-a-translation)

## Relax contractions for a learner

**Also called:** no contractions for a beginner, early braille reader, partial contractions, grade 1 for a learner, teach contractions in stages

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

**Check:** the Braille View uses only the contractions allowed up to the level you chose.

**Example:**

- **Source:** the lowercase phrase `the cat and the dog`, for a learner taught through Unit 3.
- **Do:** set **Braille Standard** to **UEB-UNCONTRACTED**, set **Relax Level** to **Unit 3**, and select **OK**.
- **Result:** "the" and "and" are contracted and the other words are spelled out. Fully Uncontracted spells out all five words.
- **Braille ASCII**, made with LibLouis 3.40 and not with BrailleBlaster, so compare it with your own Braille View. Fully Uncontracted gives `THE CAT AND THE DOG`. Unit 3 gives `! CAT & ! DOG`. BRF files may show letters in uppercase or lowercase.
- **If it did not work:** see [Translation problems](troubleshooting.md#translation-problems).

**Watch out:**

- If the **Relax Level** list is dimmed, the Braille Standard is not an uncontracted one. Change it first.
- The Relaxer covers text contractions, not math.
- The relax level is stored in BrailleBlaster, not in the document. Record the standard, the level and the reason beside the file. Check it at the start of the next job so one learner's level does not follow you into another's.
- BrailleBlaster stores the allowed contractions in the same local file as translation corrections saved with **Save Translation Locally**. Math contractions are not included. The guide does not say whether a command-line export applies the relax level, so export one file both ways and compare.
- To keep one passage exact, such as computer code, use [Change translation for a selection](#change-translation-for-a-selection), not the Relaxer.

**Related:** [Choose the braille standard](translation-and-editing.md#choose-the-braille-standard), [Change translation for a selection](translation-and-editing.md#change-translation-for-a-selection), [Correct a translation](translation-and-editing.md#correct-a-translation)

## Change translation for a selection

**Also called:** grade 1 for a word, no contractions, literal braille, computer code, Direct, Uncontracted

1. Select the text, from one word to several pages.
2. Choose **Tools > Change Translation**, use the toolbar button, or open the context menu with `Shift+F10` and choose **Change Translation**.
3. Choose one:
   - **Uncontracted** (`Ctrl+Shift+T`): grade 1 braille without contractions. It shows green in the Print View.
   - **Direct** (`Ctrl+D`): the literal ASCII translation, for when you must force a result BrailleBlaster would not otherwise allow. It shows purple in the Print View.

**Use for:** a line of code, a file name, a string that must appear exactly as typed.

**Check:** the Braille View shows the passage without contractions (Uncontracted) or as the literal ASCII you typed (Direct). On screen, the passage is green (Uncontracted) or purple (Direct) in the Print View.

**Watch out:** it applies only to the selected text, in this document.

**Related:** [Choose the braille standard](translation-and-editing.md#choose-the-braille-standard), [Relax contractions for a learner](translation-and-editing.md#relax-contractions-for-a-learner), [Correct a translation](translation-and-editing.md#correct-a-translation)

## Correct a translation

**Also called:** wrong braille, fix a word, proper noun, foreign word, undefined character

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

**Review or undo:** in the same window, select **View Corrections**. Select an entry, then **Edit Translation** or **Delete Entry**. Select **Cancel** to leave.

**Check:** the corrected character or word translates as you typed it, and **View Corrections** lists the entry.

**Example:**

- **Source:** a made-up place name, "Brightwater", that comes out with a contraction your reader's code does not want.
- **Do:** highlight the word, press `Ctrl+T`, choose **Correct Word**, choose **ASCII**, type the braille you want, and choose **Save Translation Locally**.
- **Result:** the Braille View shows the braille you typed for that word, and **View Corrections** lists "Brightwater".
- **If it did not work:** see [Translation problems](troubleshooting.md#translation-problems).

**Watch out:**

- **Save Translation Locally** writes to a file on your computer. **Save Translation Globally** saves it locally **and submits it to APH**, so the word leaves your computer. Never save a student's name globally. Save locally and delete the entry afterward.
- A Unicode character with no braille shows its character in the Print View and its **Unicode name** inside Transcriber's Notes in the Braille View. A correction lets you replace the name with an approved symbol.
- Check the source for typing mistakes first, so you do not "correct" a typo.

**Related:** [Choose the braille standard](translation-and-editing.md#choose-the-braille-standard), [Relax contractions for a learner](translation-and-editing.md#relax-contractions-for-a-learner), [Change translation for a selection](translation-and-editing.md#change-translation-for-a-selection)

## Type braille directly

**Also called:** six key, six-key entry, type dots

1. Go to **Tools > Six Key Mode**, or press `Alt+X`.
2. Press the keys for one cell together:

| Key | F | D | S | J | K | L |
| --- | --- | --- | --- | --- | --- | --- |
| Dot | 1 | 2 | 3 | 4 | 5 | 6 |

   For example, `F` alone is dot 1, `F` with `D` is dots 1-2, and `F` with `J` is dots 1-4.
3. Press `Alt+X` again to go back to normal typing.

**Check:** the braille you typed shows in both the Print View and the Braille View.

**Watch out:**

- What you type is braille, so BrailleBlaster does not translate it. What shows in the Print View also shows in the Braille View.
- APH does not recommend Six Key Mode for general work, because you lose some of the dynamic abilities that make BrailleBlaster work well. Use it only when the translation needs it.
- It is **one shared setting** with the Table Editor. If you leave it on, the next thing you type in the Print View is braille. Check the state before typing.
- If it will not work, the cause is most likely your keyboard. Not every keyboard registers several letters pressed at once.

## Find and replace text

**Also called:** search, change all, replace all, find a word

1. Go to **Edit > Find...** (`Ctrl+F`). The window remembers your last search, including any formatting.
2. Type the text in **Find**. BrailleBlaster looks for exactly the characters you type, including punctuation and symbols. Any number of spaces matches any number of spaces. A straight apostrophe finds a curly one and the other way round. It also finds text that is only partly bold or italic.
3. Optional: tick **Match Case**. Tick **Whole Word** to match only when no letter or number sits directly before or after. A space or punctuation is allowed. Under **Direction**, choose **Down** (the default) or **Up**.
4. Select **Find Next**. BrailleBlaster highlights the next match in the Print View. At the end of the document it tells you. Select **OK** to carry on from the other end, or **Close** to stop. If there is nothing to find it says **Word Not Found**.
5. To replace, type the new text in **Replace With**. Leave it empty to delete the found text.
6. Select **Replace** to change the highlighted match. BrailleBlaster then highlights the next one. Or select **Replace All** to change every match at once. It tells you how many it replaced.
7. Select **Close**.

**Repeat a search:** `F3` finds the next match and `Shift+F3` the previous, from the cursor, with the window open or closed. They only find. They never replace.

**Check:** read the count that **Replace All** reports, then look at a few results.

**Example:**

- **Source:** the text "Colour, colour and COLOUR". You want American spelling.
- **Do:** choose **Edit > Find...** (`Ctrl+F`), type `colour` in **Find**, type `color` in **Replace With**, and select **Replace All**.
- **Result with Match Case off:** "Color, color and COLOR". The replacement copies the capitalisation of each match.
- **Result with Match Case on:** only the exact word "colour" changes, giving "Colour, color and COLOUR".
- **If it did not work:** see [Messages and what they mean](messages.md#find-and-replace). Text in a table is never changed by Replace.

**Watch out:**

- **Replace and Replace All do not change text in tables.** Replace shows a message, and Replace All reports how many matches it found in tables. Change those in the Table Editor.
- Find does not find text that runs across two paragraphs or other blocks.
- **Match Case** unticked: the replacement copies the capitalisation of what it replaces. All capitals gives all capitals, and a capital first letter gives a capital first letter. **Match Case** ticked: it goes in exactly as typed. Capitals you type are never made lowercase.
- A non-breaking space shows as a black square (■) in the text boxes.
- Undo a Replace All with `Ctrl+Z` once. Each single Replace is undone one at a time.
- Replace All is global. Save a dated copy first, and tick **Whole Word** and **Match Case**. Ask: can this occur inside another word, does case matter, could it hit headings or page information?

**Related:** [Find and replace by formatting](translation-and-editing.md#find-and-replace-by-formatting)

## Find and replace by formatting

**Also called:** find bold, find a style, change a style everywhere

**When:** the same formatting error repeats through a document, such as every bold paragraph that stands in for a heading.

**Related:** [Find and replace text](translation-and-editing.md#find-and-replace-text)

### Find formatted text

1. Open **Edit > Find...** (`Ctrl+F`) and select **Formatting** beside **Find**. The button changes to **Close Formatting**.
2. Choose a category. **Styles** covers styles and margins. **Text Attributes** covers emphasis and translation. **Containers** covers boxes and similar blocks.
3. Pick an item from the list and select **Add**. Add as many as you like. BrailleBlaster finds only text that matches **all** of them.
4. Tick **Not** before **Add** to find text that does **not** have that formatting. For example, "The" with Not and Heading 1 finds every "The" outside Heading 1.
5. Select **Close Formatting**. The conditions stay listed under the box.
6. Select **Find Next**. You can leave **Find** empty to search for formatting alone. With "Bold" added, each stretch of bold text is one match.

**Check:** each match is highlighted in the Print View, and the conditions are listed under the Find box.

### Replace formatting

1. Set up the Find side as above.
2. Select **Formatting** beside **Replace With**. Here you can choose **Styles** and **Text Attributes**, not Containers.
3. Pick an item and select **Add**.
4. To change only the formatting, leave **Replace With** empty. To change the text too, type the new text. Attributes then go on the new text only.
5. Select **Find Next** then **Replace**, or **Replace All**.

**Check:** the text and formatting changed as you set them. `Ctrl+Z` undoes a Replace All once.

**Watch out:**

- A **style** applies to the **whole paragraph or block** that holds the found text.
- You can add only one style under **Replace With**. To choose another, select **Reset** and start again.
- To take an attribute off, tick **Remove** before **Add** (Text Attributes only). You cannot remove a style, only replace it. Put the old style in Find and the new one in Replace.
- If Find is empty and you add no Replace text or formatting, BrailleBlaster shows "Choose Replace With text or formatting!" and changes nothing.
- **Reset** clears both boxes and all formatting, unticks Match Case and Whole Word, and sets Direction to Down. Earlier searches stay in the drop-down lists.

Further reading in the Training course (on GitHub, outside this manual): [Lesson 11, Using the Contraction Relaxer](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/11-contraction-relaxer.md), [Lesson 12, Global Find and Replace with Formatting](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/12-find-and-replace.md), and [Lesson 28, Editing the Translation](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/28-editing-the-translation.md).

Report a problem with this page: [open a GitHub issue form for this page](https://github.com/mrhunsaker/BrailleBlaster_Manual/issues/new?title=Problem%20on%20page%3A%20Translation%2C%20corrections%2C%20and%20editing%20tools&body=Page%3A%20translation-and-editing.md%0ATask%20or%20section%3A%0ABrailleBlaster%20version%20%28Help%20%3E%20About%29%3A%0AWhat%20I%20expected%3A%0AWhat%20happened%3A%0A%0ADo%20not%20include%20student%20information.). It opens outside this manual. Do not put student information in it.
