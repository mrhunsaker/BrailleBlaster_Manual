# BrailleBlaster Click-by-Click Training Guide

A separate, task-oriented companion to the [BrailleBlaster v3 Training curriculum](https://github.com/mrhunsaker/BrailleBlaster_Training/tree/main). This is a standalone mdBook project; it does not modify or extend the source repository.

## Scope

This guide follows all 54 numbered curriculum lessons, the nine integrated labs, and the capstone. Its purpose is to turn each concept into an executable procedure with two access paths:

1. **Toolbar / pointer path** — the visible control, toolbar group, menu, dialog, field, and confirmation action.
2. **Keyboard / NVDA screen-reader path** — documented direct shortcuts first; otherwise menu-bar access, menu navigation, dialog navigation, and a verification cue.

## Application baseline

The source curriculum follows APH BrailleBlaster 3.x and is updated for 3.3. Menu names, tool availability, mnemonics, and toolbar arrangement can vary by release and operating system. Confirm the installed version under **Help > About BrailleBlaster** before using a procedure.

## Important accuracy rule

A menu path is not proof of a toolbar button, and a keyboard shortcut is not proof of an Alt-menu mnemonic. This draft includes only shortcuts documented by the source curriculum. Where an exact toolbar control or mnemonic was not established in the source material, the procedure is explicitly marked for live verification rather than guessing.

> [!WARNING]
> Do not treat an unverified toolbar label, menu mnemonic, or screen-reader announcement as established behavior. Confirm it in the installed BrailleBlaster build before using it in instruction.

## Build

Install mdBook, then run:

```sh
mdbook build
mdbook serve
```

See `verification.md` before publishing this guide as a tested accessibility resource.


## Primary accessibility environment

The primary screen-reader target is **Windows 11 + NVDA** (not Windows Narrator).
Before braille proofreading, set NVDA's punctuation/symbol level to **All** and
use the highest practical speech-detail/verbosity settings available. See
[Accessibility and keyboard conventions](accessibility.md) for the step-by-step
setup and keyboard navigation rules.
