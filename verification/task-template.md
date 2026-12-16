# Task template

Copy this into a chapter as a `##` section. Delete lines that do not apply. The checker (`scripts/check_companion_manual.py`) and the task linter (`scripts/lint_tasks.py`) enforce the rules in CONTRIBUTING.md.

```markdown
## Verb the thing the reader wants to do

**Also called:** the plain words people use, old names, print terms

**When:** one line, only if the title does not already say.

1. One action, with its result. Write menu paths as **Menu > Item** and the shortcut in brackets, for example **File > Open** (`Ctrl+O`).
2. Say "select", not "click". Say "context menu" (`Shift+F10`), not "right-click".
3. Keep to nine steps. Split a longer task into two.

**Check:** how to see it worked, with the non-visual check first. Use **Done when:** for a decision or planning task.

**Example:**

- **Source:** your own short text, with invented names.
- **Do:** the keys or menu choices.
- **Result:** what the Print View, Braille View, Style View or Braille Preview shows.
- **If it did not work:** see [the matching section](troubleshooting.md#structure-and-style-problems).

**Watch out:** the one or two ways it really goes wrong, stated once.

**Related:** [Another task](page.md#another-task), [One more](page.md#one-more)
```

After you add a task:

1. Add its shortcuts and menu paths to `data/shortcuts.json` and `data/menus.json` with their source.
2. Run `python3 scripts/build_task_index.py`.
3. Add any new message to `my-book/src/messages.md`, and any new term to the glossary.
4. Add what is unconfirmed to `data/status.json`, then run `python3 scripts/build_status.py`.
5. Run `python3 scripts/check_companion_manual.py`.
