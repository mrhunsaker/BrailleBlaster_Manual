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

## Publishing gate

> [!WARNING]
> Do not label a procedure “screen-reader tested” until a tester has completed it on the named configuration. Where a toolbar button is not exposed to assistive technology, provide an accessible menu/keyboard route and log the defect rather than describing a visual-only button as accessible.
