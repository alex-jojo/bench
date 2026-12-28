---
name: state-prediction-p02-h15
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

```markdown
# Skill: State-Transition Rules for Glyphs g1, g2, and g3

## Supported Rules

### Glyph g1
- **Rule**: Clicking a cell with glyph g1 flips its value (0→1, 1→0). Neighbors are **unchanged**.
- **Evidence**: 
  - Clicking F (g1) when it was 0 flipped it to 1 (step 3).
  - Clicking D (g2) when it was 0 flipped it to 1 (step 5).
  - Clicking G (g3) when it was 1 flipped it to 0 (step 6).
- **Unconfirmed**: The sixth step shows a neighbor (H) changing, but this may be due to boundary effects or other rules not fully specified.

### Glyph g2
- **Rule**: Clicking a cell with glyph g2 flips its value (0→1, 1→0). Neighbors are **unchanged**.
- **Evidence**: 
  - Clicking D (g2) when it was 0 flipped it to 1 (step 5).
  - Clicking G (g3) when it was 1 flipped it to 0 (step 6).
- **Unconfirmed**: The sixth step shows a neighbor (H) changing, but this may be due to boundary effects or other rules not fully specified.

### Glyph g3
- **Rule**: Clicking a cell with glyph g3 flips its value (0→1, 1→0). Neighbors are **unchanged**.
- **Evidence**: 
  - Clicking B (g3) when it was 0 flipped it to 1 (step 1).
  - Clicking I (g3) when it was 1 flipped it to 0 (step 2).
  - Clicking G (g3) when it was 1 flipped it to 0 (step 6).
- **Unconfirmed**: The sixth step shows a neighbor (H) changing, but this may be due to boundary effects or other rules not fully specified.

## Application Procedure

1. **Identify the glyph of the clicked cell** (g1, g2, or g3).
2. **Check the current value** of the clicked cell:
   - If it is 0, flip it to 1.
   - If it is 1, flip it to 0.
3. **Do not change any neighboring cells** (neighbors are unchanged per the inferred rule).
4. **Apply the changes simultaneously** using the original board state before the click.

## Uncertainties
- The sixth step (clicking G with glyph g3) shows a neighbor (H) changing, which contradicts the rule of unchanging neighbors. This may be due to boundary effects or an incomplete rule definition. Further observations are needed to resolve this ambiguity.
- The rules for g1, g2, and g3 are currently inferred to be identical, which may not align with the problem's setup. Additional steps or trajectories would be required to distinguish between the glyphs' rules definitively.
```
