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
- [Build a math template](#build-a-math-template)
- [Build a text grid](#build-a-text-grid)
- [Build a number line](#build-a-number-line)
- [Check your math](#check-your-math)

## Decide whether text is math

1. Is it a number, letter or sign that stands for a **quantity or operation**? If not, it is text. Leave it alone.
2. Is the hyphen or letter part of a **compound word** or a **name**, such as *well-known* or *x-ray*? Then it is text.
3. Is it an **expression with more than one part**, such as `a + b` or `x^2`? Flag it as math.
4. Is it a **single variable** in a sentence, such as *where r is the radius*? Follow your agency style sheet, and be consistent.
5. Is the structure **complex**, such as nested fractions, roots or matrices? Build it in the [ASCII Math Hub](#build-an-equation-in-the-ascii-math-hub) or [Spatial Math Editor](#build-a-matrix-or-aligned-equations).

**Watch out:** numbers in a sentence, such as *120 miles in 2 hours*, are not math to flag.

**Done when:** each expression is either flagged as math or left as text, and you can say why.

**Related:** [Flag text as math](math.md#flag-text-as-math), [Wrap math in Nemeth or numeric-passage indicators](math.md#wrap-math-in-nemeth-or-numeric-passage-indicators), [Build an equation in the ASCII Math Hub](math.md#build-an-equation-in-the-ascii-math-hub), [Check your math](math.md#check-your-math)

## Choose the code and the math table

**When:** at the start of the job. Changing the whole document's code later is a big decision.

1. Go to **Settings > Translation Settings**.
2. Choose the **Braille Standard**. For math with Nemeth, pick **UEB-PLUS-NEMETH**. For a learner who is also on a relaxed contraction level, pick **UEB-UNCONTRACTED-PLUS-NEMETH**.
3. If offered, choose the **default math translation table**.
4. Select **OK** for this document, or **Make Default** for future documents.

The full list of standards is in [Reference tables](reference-tables.md#braille-standards-and-profile-names).

**Done when:** Translation Settings shows the standard you chose, and you have recorded it.

## Flag text as math

**Also called:** math translation, equation, pink text

1. Select the text that is mathematics.
2. Press `Ctrl+M`, or go to **Math > Toggle Math Translation**, or open the context menu with `Shift+F10` and choose **Math**. The text turns **bright pink** in the Print View.
3. Check the Braille View.

**Check:** the Braille View shows math translation. On screen the text is also pink in the Print View.

**Example:**

- **Source:** the sentence "Solve x + 2 = 5 for x."
- **Do:** select `x + 2 = 5` and press `Ctrl+M`.
- **Result:** only that part is pink in the Print View. The Braille View translates it as math, and the rest of the sentence as ordinary text.
- **If it did not work:** see [Math problems](troubleshooting.md#math-problems).

**Watch out:**

- Press `Ctrl+M` again on selected text to take the flag off.
- If hyphens in compound words came out as minus signs, you flagged too much. Remove the flag from the prose.
- An equation that reads as ordinary prose in braille was not flagged.
- Turn on **View > Toolbar > Math** so the math buttons are visible. **Math > Math Help** explains each button.

**Related:** [Decide whether text is math](math.md#decide-whether-text-is-math), [Wrap math in Nemeth or numeric-passage indicators](math.md#wrap-math-in-nemeth-or-numeric-passage-indicators), [Build an equation in the ASCII Math Hub](math.md#build-an-equation-in-the-ascii-math-hub), [Check your math](math.md#check-your-math)

## Wrap math in Nemeth or numeric-passage indicators

**Also called:** Nemeth indicators, numeric passage, block, inline

Choose one math family for the whole document, set by the student's code. Do not mix the two.

**Nemeth within UEB**

1. Select the math text already flagged with `Ctrl+M`.
2. Choose **Math > Nemeth Block** for a displayed equation that stands alone, or **Math > Nemeth Inline** for math inside a sentence.
3. Check the Braille View for the indicators on both sides.

**UEB Technical Material**

1. Select the flagged math.
2. Choose **Math > Numeric Passage Block** or **Numeric Passage Inline**, only where a numeric passage is needed.

**Block** puts the indicators on the lines before and after the material. **Inline** puts them directly before and after it, separated only by a space.

**Check:** the Braille View shows the indicators on both sides of each passage.

**Watch out:** choose one math family for the whole document and do not mix the two.

**Related:** [Decide whether text is math](math.md#decide-whether-text-is-math), [Flag text as math](math.md#flag-text-as-math), [Build an equation in the ASCII Math Hub](math.md#build-an-equation-in-the-ascii-math-hub), [Check your math](math.md#check-your-math)

## Add numeric spaces to a series

1. Highlight the series of numbers.
2. Go to **Math > Numeric Series**.

Each space becomes a dot 5. Two spaces become two dot 5 cells.

**Check:** the Braille View shows dot 5 where each space was.

## Build an equation in the ASCII Math Hub

**Also called:** type a fraction, equation, square root, integral, exponent, linear math, symbol search

**When:** an equation has structures inside structures, several scripts on one base, or anything where a stray parenthesis could silently change the meaning.

1. Put the cursor where the equation belongs.
2. Go to **Math > ASCII Math Hub**.
3. Use the tabs or **Search** to find each piece. The tabs are Operation Symbols, Miscellaneous Symbols, Relation Symbols, Greek Symbols, Logical Symbols, Grouping Symbols, Arrows, Accents, Functions, Special, Examples and Search. **Special** holds column vectors, complex subscripts, matrices and script-order templates. **Examples** shows common structures such as a complex fraction or an exponent, with an image. **Show Tabs** on the Hub toolbar hides or shows tabs. In **Search**, type an ASCII Math symbol and select **OK**.
4. Build the equation in the entry area.
5. Select **Insert** to place it at the cursor.
6. Check the Braille View. On screen the equation is also pink in the Print View.

**Also useful:** **Settings > Full Screen** in the Hub makes it full screen, and the plus and minus buttons beside **Font Size** change the text size.

**Watch out:** in 3.3, spaces in ASCII Math only separate symbols. `x + y` and `x+y` give the same braille. To get a space in the braille, type a backslash and a space (`\ `). Notes written for earlier versions did the opposite.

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

**Example:**

- **Source:** the fraction a plus b over c minus d.
- **Do:** put the cursor where it belongs, choose **Math > ASCII Math Hub**, type `(a + b)/(c - d)`, and select **Insert**.
- **Result:** the equation is pink in the Print View, and the Braille View shows a fraction with its numerator and denominator.
- **If it did not work:** see [Math problems](troubleshooting.md#math-problems).

**Related:** [Decide whether text is math](math.md#decide-whether-text-is-math), [Flag text as math](math.md#flag-text-as-math), [Wrap math in Nemeth or numeric-passage indicators](math.md#wrap-math-in-nemeth-or-numeric-passage-indicators), [Check your math](math.md#check-your-math)

## Edit an equation you already entered

1. Put the cursor in the math, or select it.
2. Go to **Math > ASCII Math Hub**.
3. Use **Previous Math** and **Next Math** to step through every math element in the document.
4. Change the equation, then choose **Replace Current Math** instead of **Insert**.

**Check:** the Braille View shows the changed equation, and the old version is gone.

## Build a matrix or aligned equations

**Also called:** spatial math, system of equations, aligned equations

**When:** position carries meaning: a matrix, aligned equations, a system, a fractional comparison.

1. Put the cursor where the spatial math belongs, or inside spatial math you want to change. You cannot edit spatial math in the Print View.
2. Go to **Math > Spatial Math Editor**.
3. Choose the **Container Type**: Number Line Editor, Matrix, Math Templates, or Regular Text.
4. Review the general settings. The **Settings** menu changes with the container type and translation. It lets you apply Nemeth Passage Indicators, a Grade 1 Passage or Numeric Passage Indicators inline.
5. For a **Matrix**, set:
   - **Translation:** Uncontracted, Direct, ASCII Math or Literary.
   - **Add Ellipsis to Blank Cells**.
   - **Grouping Device:** bracket, parentheses, brace or vertical bar, each also in a "big" form.
   - **Wide Overflow Style:** Block and Blank Line, or Indent Columns, for a matrix too wide for one braille page.
6. Use the **Row** and **Column** controls to reach the size you need. **Previous** moves back, **Next** moves forward or adds one, and **Delete** removes one. A matrix can have up to 9 rows and 9 columns.
7. Select **Insert**, or **Cancel** to discard.

**Check:** the Braille View shows the matrix or layout with the grouping device and ellipsis you chose.

**Watch out:**

- Do not fake a matrix or a system with spaces and line breaks. If one is misaligned, rebuild it here.
- If you choose **Indent Columns** but only one cell is too long for a braille page, BrailleBlaster uses **Block and Blank Line** instead, so the matrix fits.
- Wide overflow depends on your Page Properties. Set the page first.

**Related:** [Build a math template](math.md#build-a-math-template), [Build a text grid](math.md#build-a-text-grid), [Build a number line](math.md#build-a-number-line)

## Build a math template

**Also called:** stacked arithmetic, long division, addition problem, column math

**When:** a worked arithmetic problem, such as a stacked sum or a long division, needs its layout kept.

1. Put the cursor in place and go to **Math > Spatial Math Editor**.
2. Set **Container Type** to **Math Templates**.
3. Choose the **Template Type**: Simple Template, Fraction Template or Division Template.
4. Choose the **Operator**: Plus, Minus or Multiply. You can also change it from the drop-down in the text area.
5. Set **Operands**, the number of operands, up to 20.
6. Set **Solution** to **True** if the solution should appear, then enter it. **False** shows no solution.
7. Fill in the boxes and select **Insert**.

**Check:** the Braille View shows the operands, the operator and, if you chose it, the solution.

**Watch out:** choose the operator before you enter operands, and set Solution to True only when the print shows one.

**Related:** [Build a matrix or aligned equations](math.md#build-a-matrix-or-aligned-equations), [Build a text grid](math.md#build-a-text-grid), [Build a number line](math.md#build-a-number-line)

## Build a text grid

**When:** any text must sit in a grid with chosen alignment.

1. Put the cursor in place and go to **Math > Spatial Math Editor**.
2. Set **Container Type** to **Regular Text**.
3. Set **Vertical Alignment**: Top, Center or Bottom.
4. Set **Horizontal Alignment**: Right, Center, Left or Trim.
5. Use the **Row** and **Column** controls, fill in the grid, and select **Insert**.

**Check:** the grid appears with the vertical and horizontal alignment you set.

**Watch out:** a grid built here is spatial. It cannot be edited in the Print View, so reopen the Spatial Math Editor to change it.

**Related:** [Build a matrix or aligned equations](math.md#build-a-matrix-or-aligned-equations), [Build a math template](math.md#build-a-math-template), [Build a number line](math.md#build-a-number-line)

## Build a number line

**Also called:** interval, graph of an inequality, open circle, closed circle

1. Put the cursor where the number line belongs. Open **Math > Spatial Math Editor** and choose **Number Line Editor** as the Container Type.
2. Set the options **before** you enter values, because several change how values are read. They are Reduce Fraction, Beveled Fraction, Add Arrows to Line, Stretch Across Page, Remove Leading Zeros and **Number Line View**.
   - **Math Entry:** labels entered as math.
   - **User Text:** labels that are not math. It also offers a **Line Marker** option, for up to 10 markers along the line.
3. Choose **Points**, **Interval** or **None**.
4. For an Interval, set **Start Interval Type** and **End Interval Type** to **Empty Circle**, **Full Circle** or **None**, to match the print.
5. Fill in **Count By** (the step between labelled numbers), **Line Start** and **Line End**. For an Interval, also **Interval Start** and **Interval End**. BrailleBlaster builds the line once the values agree.
6. Select **Insert**.

**Check:** the circles and the open or closed ends match the **mathematical meaning** of the print, not how the graphic looks.

**Watch out:** set the options before you enter values, because several of them change how values are read.

**Related:** [Build a matrix or aligned equations](math.md#build-a-matrix-or-aligned-equations), [Build a math template](math.md#build-a-math-template), [Build a text grid](math.md#build-a-text-grid)

## Check your math

1. Make sure every expression that is math is flagged, and nothing else is. On screen, math is pink in the Print View. Without colour, use **Previous Math** and **Next Math** in the ASCII Math Hub to step through every math element.
2. In the Braille View, check that Nemeth or numeric-passage indicators surround each passage.
3. Check that minus signs, multiplication signs and parentheses translated as math and not as prose.
4. If the math came from a PDF or a picture, retype it. Do not trust extraction.
5. If you cannot see colour, use **Previous Math** and **Next Math** and the Braille View. See [When a visual cue is the only cue](accessibility.md#when-a-visual-cue-is-the-only-cue).

**Done when:** every math expression, and nothing else, shows math indicators and symbols in the Braille View. On screen, all of it is pink.

**Related:** [Decide whether text is math](math.md#decide-whether-text-is-math), [Flag text as math](math.md#flag-text-as-math), [Wrap math in Nemeth or numeric-passage indicators](math.md#wrap-math-in-nemeth-or-numeric-passage-indicators), [Build an equation in the ASCII Math Hub](math.md#build-an-equation-in-the-ascii-math-hub)

Further reading in the Training course (on GitHub, outside this manual): [Lesson 7, The Math Translation Toggle](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/07-math-translation-toggle.md), [Lesson 8, Complex Equations and the ASCII Math Hub](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/08-ascii-math-hub.md), [Lesson 9, The Spatial Math Editor](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/09-spatial-math-editor.md), [Lesson 10, Spatial Number Lines](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/10-spatial-number-lines.md), and [Lesson 29, UEB Technical Material, Numeric Passages, and Other Codes](https://github.com/mrhunsaker/BrailleBlaster_Training/blob/main/my-book/src/lessons/29-ueb-technical-and-numeric-material.md).

Report a problem with this page: [open a GitHub issue form for this page](https://github.com/mrhunsaker/BrailleBlaster_Manual/issues/new?title=Problem%20on%20page%3A%20Math&body=Page%3A%20math.md%0ATask%20or%20section%3A%0ABrailleBlaster%20version%20%28Help%20%3E%20About%29%3A%0AWhat%20I%20expected%3A%0AWhat%20happened%3A%0A%0ADo%20not%20include%20student%20information.). It opens outside this manual. Do not put student information in it.
