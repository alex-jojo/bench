---
name: state-prediction-p10-h13
description: |
  Skill for Transition Rules of Glyphs g1, g2, g3 with cell toggle reuse
---

# Skill for Transition Rules of Glyphs g1, g2, g3

## Purpose
Apply glyph-specific transition rules based on cell state, using a shared cell toggle operation.

## When to Use
- When handling transition rules for glyphs g1, g2, and g3
- After initializing the board state and identifying the clicked cell

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's position on the board (for boundary checks)
- The glyph type (g1, g2, or g3) of the clicked cell

## Workflow
1. **Identify the glyph** of the clicked cell (A-I).
2. **Check the original state** (0 or 1) of the clicked cell.
3. [reuse skill: toggle-cell-value | when: cell is clicked | provides: value toggle]
4. **Apply glyph-specific neighbor toggles** based on original state:
   - **g1**: If state is 0 → toggle adjacent cells; if 1 → toggle adjacent cells (no self toggle)
   - **g2**: If state is 0 → toggle adjacent cells; if 1 → no additional toggles
   - **g3**: No additional toggles (self toggle only)
5. **Clamp changes** to the board boundaries (no wrap-around)

## Verification
- Confirm the clicked cell's value has changed (0 ↔ 1) via toggle-cell-value
- Validate glyph-specific neighbor toggles match the original state rules
- Ensure boundary constraints are respected

## Constraints / Guardrails
- Depends on toggle-cell-value for core value flipping
- Glyph-specific rules must handle neighbor toggles independently
- Respects board boundaries (no wrap-around)
- Must be applied simultaneously with other cell changes

## Output
The clicked cell's value is toggled (0 ↔ 1) via toggle-cell-value, with glyph-specific neighbor toggles applied based on original state.
