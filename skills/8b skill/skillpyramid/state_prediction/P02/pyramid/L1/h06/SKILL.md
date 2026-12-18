---
name: state-prediction-p02-h06
description: |
  Skill for Transition Rules of Glyphs g1, g2, g3 with core toggle operation reused
---

# Skill for Transition Rules of Glyphs g1, g2, g3

## Purpose
Apply glyph-specific transition rules using a shared toggle operation for cell value inversion.

## When to Use
When handling transition rules for glyphs g1, g2, and g3 that involve cell value flipping with optional neighbor effects.

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's position on the board (row, column)
- The glyph type (g1, g2, or g3)

## Workflow
1. **Identify Glyph**: Determine the glyph of the clicked cell (g1, g2, or g3). 
2. **Check Value**: Note the current value (0 or 1) of the clicked cell.
3. **Toggle Cell**:
   - [reuse skill: toggle-cell | when: cell value flip | provides: 0↔1 inversion]
4. **Apply Glyph-Specific Rules**:
   - **g1**: If original value was 1 → flip cell below; if 0 → no neighbor effect
   - **g2**: No neighbor effects (always self-flip)
   - **g3**: If original value was 1 → flip cell to the right; if 0 → no neighbor effect
5. **Boundary Handling**: For edge cells, ensure neighbor flips respect board boundaries

## Verification
- Confirm the clicked cell's value has changed via toggle-cell
- Validate neighbor flips match glyph-specific rules based on original value
- Ensure boundary cells respect board limits

## Constraints / Guardrails
- Depends on toggle-cell for core value inversion
- Neighbor effects depend on glyph type and original value
- Boundary cells prevent invalid neighbor flips

## Output
The clicked cell's value is inverted (0↔1) with optional neighbor effects based on glyph type and original value
