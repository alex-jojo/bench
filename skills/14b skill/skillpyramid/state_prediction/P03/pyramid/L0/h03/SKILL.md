---
name: state-prediction-p03-h03
description: |
  State-Transition Rules for Glyphs g1, g2, and g3
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Glyph g1 (Observed in Button B, H, I)
- **Evidence**: Only one click on a g1 cell (button B) was recorded in the trajectory. The clicked cell (B) was originally `0` and flipped to `1` when clicked. No neighboring cells changed.
- **Rule**: When a g1 cell is clicked and its original value is `0`, it flips to `1`. The effect is limited to the clicked cell itself. No data exists for g1 cells with original value `1` in this trajectory, so the rule for `1` remains untested.
- **Application**: Clicking a g1 cell with original value `0` flips it to `1`. For g1 cells with original value `1`, the effect is unknown based on this data.

## Glyph g2 (Observed in Buttons A, C, F)
- **Evidence**: Clicks on g2 cells (A, C, F) occurred in the trajectory. 
  - Clicking F (original `0`) flipped it to `1`.
  - Clicking A (original `1`) flipped it to `0`.
  - No neighboring cells changed in any of these cases.
- **Rule**: When a g2 cell is clicked, it flips its value (0→1 or 1→0), regardless of its original state. The effect is limited to the clicked cell itself.
- **Application**: Clicking any g2 cell toggles its value. Neighboring cells are unaffected.

## Glyph g3 (Observed in Buttons D, E, G)
- **Evidence**: Clicks on g3 cells (D, E, G) occurred in the trajectory. 
  - Clicking D (original `1`) flipped it to `0`.
  - Clicking D again (original `0`) flipped it to `1`.
  - Clicking E (original `1`) flipped it to `0`.
  - Clicking G (original `0`) flipped it to `1`.
  - No neighboring cells changed in any of these cases.
- **Rule**: When a g3 cell is clicked, it flips its value (0→1 or 1→0), regardless of its original state. The effect is limited to the clicked cell itself.
- **Application**: Clicking any g3 cell toggles its value. Neighboring cells are unaffected.

## Summary of Rules
- **All glyphs (g1, g2, g3)**: Clicking a cell with any of these glyphs toggles its value (0→1 or 1→0), regardless of its original state.
- **No neighbor effects**: In all observed cases, only the clicked cell changed. No evidence of neighbor interactions exists in the provided trajectory.
- **Unresolved Cases**: For g1, the rule for original value `1` is untested. For all glyphs, the absence of neighbor effects in the data does not rule out potential interactions in other scenarios.
