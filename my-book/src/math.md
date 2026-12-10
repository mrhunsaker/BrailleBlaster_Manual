# Math

Braille has too few symbols for print to map one to one. A hyphen and a minus sign, or the letter *x* and a multiplication sign, look different in print but would translate the same way without help. You tell BrailleBlaster which text is math, and it uses math rules for that text only.

**Tasks in this chapter**

- [Decide whether text is math](#decide-whether-text-is-math)
- [Choose the code and the math table](#choose-the-code-and-the-math-table)
- [Flag text as math](#flag-text-as-math)
- [Wrap math in Nemeth or numeric-passage indicators](#wrap-math-in-nemeth-or-numeric-passage-indicators)
- [Add numeric spaces to a series](#add-numeric-spaces-to-a-series)
- [Build an equation in the ASCII Math Hub](#build-an-equation-in-the-ascii-math-hub)
- [Edit an equation you already entered](#edit-an-equation-you-already-entered)
- [Build a matrix or aligned equations](#build-a-matrix-or-aligned-equations)
- [Build a number line](#build-a-number-line)
- [Check your math](#check-your-math)

## Decide whether text is math

1. Is it a number, letter or sign that stands for a **quantity or operation**? If not, it is text. Leave it alone.
2. Is the hyphen or letter part of a **compound word** or a **name**, such as *well-known* or *x-ray*? Then it is text.
3. Is it an **expression with more than one part**, such as `a + b` or `x^2`? Flag it as math.
4. Is it a **single variable** in a sentence, such as *where r is the radius*? Follow your agency style sheet, and be consistent.
5. Is the structure **complex**, such as nested fractions, roots or matrices? Build it in the [ASCII Math Hub](#build-an-equation-in-the-ascii-math-hub) or [Spatial Math Editor](#build-a-matrix-or-aligned-equations).

Numbers in a sentence, such as *120 miles in 2 hours*, are not math to flag.

## Choose the code and the math table

**When:** at the start of the job. Changing the whole document's code later is a big decision.

1. Go to **Settings > Translation Settings**.
2. Choose the **Braille Standard**. For math with Nemeth, pick **UEB-PLUS-NEMETH**. For a learner who is also on a relaxed contraction level, pick **UEB-UNCONTRACTED-PLUS-NEMETH**.
3. If offered, choose the **default math translation table**.
4. Select **OK** for this document, or **Make Default** for future documents.

The full list of standards is in [Reference tables](reference-tables.md#braille-standards-and-profile-names).

## Flag text as math

1. Select the text that is mathematics.
2. Press `Ctrl+M` (**Math > Toggle Math Translation**). The text turns **bright pink** in the Print View.
3. Check the Braille View.

**Watch out:**

- Press `Ctrl+M` again on selected text to take the flag off.
- If hyphens in compound words came out as minus signs, you flagged too much. Remove the flag from the prose.
- An equation that reads as ordinary prose in braille was not flagged.
- To bring math in from outside, **Edit > Paste as Math** is available.
- Turn on **View > Toolbar > Math** so the math buttons are visible. **Math > Math Help** explains each button.

## Wrap math in Nemeth or numeric-passage indicators

Choose one math family for the whole document, set by the student's code. Do not mix the two.

**Nemeth within UEB**

1. Select the math text already flagged with `Ctrl+M`.
2. Choose **Math > Nemeth Block** for a displayed equation that stands alone, or **Math > Nemeth Inline** for math inside a sentence.
3. Check the Braille View for the indicators on both sides.

**UEB Technical Material**

1. Select the flagged math.
2. Choose **Math > Numeric Passage Block** or **Numeric Passage Inline**, only where a numeric passage is needed.

**Block** puts the indicators on the lines before and after the material. **Inline** puts them directly before and after it, separated only by a space.

## Add numeric spaces to a series

1. Highlight the series of numbers.
2. Go to **Math > Numeric Series**.

Each space becomes a dot 5. Two spaces become two dot 5 cells.

## Build an equation in the ASCII Math Hub

**When:** an equation has structures inside structures, several scripts on one base, or anything where a stray parenthesis could silently change the meaning.

1. Put the cursor where the equation belongs.
2. Go to **Math > ASCII Math Hub**.
3. Use the category tabs or **Search** to find each piece. The tabs include Fractions, Radicals, Scripts, Big Operators, Grouping, Relations, Greek Letters and Examples. The **Examples** tab is the quickest start for a whole pattern.
4. Build the equation in the entry area.
5. Select **Insert** to place it at the cursor.
6. Check that it is pink in the Print View, then check the Braille View.

**Spaces (3.3):** spaces in ASCII Math now only separate symbols. `x + y` and `x+y` give the same braille. To get a space in the braille, type a backslash and a space (`\ `). Notes written for earlier versions did the opposite.

**Linear ASCII Math you may meet or type**

| Math | ASCII Math |
| --- | --- |
| Fraction | `a/b` |
| Exponent | `x^2` |
| Subscript and superscript | `x_k^(2n+1)` |
| Nested fraction | `(a + b/c) / (d - e/f)` |
| Definite integral | `int_0^pi sin(x) dx = 2` |
| Summation | `sum_(i=1)^n i^2 = (n(n+1)(2n+1))/6` |
| Limit | `lim_(x->oo) (1 + 1/x)^x = e` |
| Nested radical | `sqrt(x + sqrt(y + sqrt(z)))` |
| Matrix | `[[3,-1],[2,5]]` |
| System of equations | `{(2x+y-z=4),(x-y+2z=-1),(3x+2y+z=7):}` |
| Piecewise | `f(x) = {(x^2, "if " x>=0),(-x^2, "if " x<0):}` |

**Check:** the fraction bar, radical and script boundaries land where they should mathematically. Do not compare typed characters one by one with a key. Small differences in spacing or extra parentheses can give identical, correct braille.

## Edit an equation you already entered

1. Put the cursor in the math, or select it.
2. Go to **Math > ASCII Math Hub**.
3. Use **Previous Math** and **Next Math** to step through every math element in the document.
4. Change the equation, then choose **Replace Current Math** instead of **Insert**.

## Build a matrix or aligned equations

**When:** position carries meaning: a matrix, aligned equations, a system, a long division, a fractional comparison.

1. Put the cursor where the spatial math belongs, or inside spatial math you want to edit. It cannot be edited as ordinary Print View text.
2. Go to **Math > Spatial Math Editor**.
3. Choose the **Container Type**: Number Line Editor, Matrix, Math Templates, or Regular Text.
4. Set the options. For a **Matrix**:
   - **Translation:** Uncontracted, Direct, ASCII Math or Literary.
   - **Add Ellipsis to Blank Cells**.
   - **Grouping Device:** bracket, parentheses, brace or vertical bar, each also in a "big" form.
   - **Wide Overflow Style:** Block and Blank Line, or Indent Columns, for matrices too wide for one braille page.
5. Use the **Row** and **Column** Previous, Next and Delete controls to reach the right size.
6. Select **Insert**, or **Cancel** to discard.

**Watch out:** do not fake a matrix or a system with spaces and line breaks. It may look aligned in print but carries no structure for braille. If one is misaligned, rebuild it here.

## Build a number line

1. Put the cursor where the number line belongs. Open **Math > Spatial Math Editor** and choose **Number Line Editor** as the Container Type.
2. Set the options **before** you enter values, because several change how values are read. They are Reduce Fraction, Beveled Fraction, Add Arrows to Line, Stretch Across Page, Remove Leading Zeros and **Number Line View**.
   - **Math Entry:** labels entered as math.
   - **User Text:** labels that are not math. It also offers a **Line Marker** option for several labelled markers.
3. Choose **Points**, **Interval** or **None**.
4. For an Interval, set **Start Interval Type** and **End Interval Type** to **Empty Circle**, **Full Circle** or **None**, to match the print.
5. Fill in **Count By** (the step between labelled numbers), **Line Start** and **Line End**. For an Interval, also **Interval Start** and **Interval End**. BrailleBlaster builds the line once the values agree.
6. Select **Insert**.

**Check:** the circles and the open or closed ends match the **mathematical meaning** of the print, not how the graphic looks.

## Check your math

1. In the Print View, math is pink. Make sure all math is pink and nothing else is.
2. In the Braille View, check that Nemeth or numeric-passage indicators surround each passage.
3. Check that minus signs, multiplication signs and parentheses translated as math and not as prose.
4. If the math came from a PDF or a picture, retype it. Do not trust extraction.
5. If you cannot see colour, use **Previous Math** and **Next Math** and the Braille View. See [Accessibility](accessibility.md#when-a-visual-cue-is-the-only-cue).

Further reading: Training [Lesson 7](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/07-math-translation-toggle.md), [8](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/08-ascii-math-hub.md), [9](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/09-spatial-math-editor.md), [10](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/10-spatial-number-lines.md), [29](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/29-ueb-technical-and-numeric-material.md).
