# Verification register — required before publication

This guide is a structured first draft based on the source curriculum's lesson map, setup page, and shortcut/menu reference. It is not a claim that every toolbar control or screen-reader mnemonic has been tested on every platform.

## Verified from the source curriculum

- Current book map: 54 numbered lessons, five units, nine labs and a capstone.
- The curriculum follows BrailleBlaster 3.x, updated for 3.3.
- The documented shortcut list and menu paths reproduced in this companion.
- Contraction Relaxer is under Settings > Translation Settings in 3.3 and has no shortcut.
- TOC Builder, Volume Manager and T-Page Generator are identified by the curriculum as Debug-menu tools.
- BRF opens in Braille Preview as read-only output.

## Primary test configuration

- Operating system: Windows 11.
- Screen reader: NVDA (record the exact NVDA version in each test record).
- Brailling setup: punctuation/symbol level **All**; speech detail/verbosity at the highest practical level available.
- Windows Narrator is not the primary supported instructional path in this edition.

## Must be verified on the target installation

1. Exact toolbar group/button labels for each operation; the source curriculum does not provide a complete toolbar inventory.
2. Actual Alt-menu mnemonics on Windows 11. Mnemonics can vary by BrailleBlaster build and must be read from the running application with NVDA; do not infer them from menu labels.
3. Accessible names, roles, states and focus order of all dialogs, toolbar buttons, tree controls and custom editors.
4. ASCII Math Hub, Spatial Math Editor, T-Page Generator, TOC Builder, Volume Manager and eBraille export dialog field order.
5. Whether each menu item is exposed in the target release or requires enabling the Debug menu.
6. Screen-reader announcements and behavior with the specific supported screen reader and braille display.

## Test record template

For each task, record:

- BrailleBlaster version/build:
- Operating system (target: Windows 11):
- Screen reader and version (target: NVDA):
- Braille display (if used):
- Toolbar group and exact accessible button name:
- Menu mnemonic actually announced:
- Exact arrow/Tab sequence:
- Dialog title and control labels:
- Expected result:
- Observed result:
- Pass/fail and defect notes:

## Application verification status

**Status: source-reviewed; live application verification is pending.** No procedure in this manual should be described as live-tested solely because its shortcut or menu path appears in the source curriculum. A tester must complete the task in the target BrailleBlaster build with NVDA and record the result below.

### Priority pilot matrix

| Priority | Lessons / workflow | Required live checks |
|---|---|---|
| Critical | 11 — Contraction Relaxer | Confirm 3.3 settings location, prerequisite braille standard, dialog labels, exception behavior, and saved translation result. |
| Critical | 19 — eBraille format | Confirm export availability, dialog controls, package output, and validation in an eBraille reader/validator. |
| Critical | 23 — TOC Builder and Volume Manager | Confirm Debug-menu exposure, keyboard navigation, dialog labels, volume-break behavior, and final page references. |
| Critical | 24 — T-Page Generator | Confirm Debug-menu exposure, field order, generated page placement, numbering, and NVDA interaction. |
| High | 25–32 — Specialized content | Pilot tables, page control, images, translation correction, technical material, line numbers, glossary/index, and QA on a representative sample. |
| High | Labs 1–9 | Execute each lab with the actual source-curriculum input asset; retain before/after files and complete its QA checklist. |
| High | Capstone | Complete one end-to-end chapter with documented intake, source comparison, accessibility route, final format validation, and human approval. |
| Medium | Unit 5 reference topics | Verify external-application claims separately; do not present them as BrailleBlaster-tested workflows. |

### Required pilot record

For each matrix item, record the BrailleBlaster version/build, Windows build, NVDA version, braille display (if any), exact source asset, pointer control names, keyboard sequence, NVDA announcements, expected result, observed result, pass/fail, defect reference, tester, and date. Attach a minimal reproducible source and output sample when licensing and privacy permit.

**Release gate:** Do not mark a task “screen-reader tested” until the named configuration has been exercised end-to-end. A source-reviewed shortcut list is not a substitute for a live pilot. Do not use student-identifying content in test evidence.

## Publishing gate

> [!WARNING]
> Do not label a procedure “screen-reader tested” until a tester has completed it on the named configuration. Where a toolbar button is not exposed to assistive technology, provide an accessible menu/keyboard route and log the defect rather than describing a visual-only button as accessible.
