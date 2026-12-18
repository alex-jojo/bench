---
name: state-prediction-p08-h14
description: |
  Applies glyph-specific transition rules using a core toggle operation for the clicked cell and glyph-defined neighbor interactions
---

## Purpose
Applies glyph-specific transition rules, using a core toggle operation for the clicked cell and additional neighbor toggles based on glyph and original value.

## When to Use
- When a button is clicked and the task requires applying glyph-specific transition rules
- As part of the general transition logic for the given instance

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph (g1, g2, or g3)
- The board state before the click

## Workflow
1. Identify the clicked cell's glyph and value.
2. [reuse skill: toggle-cell-value | when: clicked cell is toggled | provides: core toggle operation]
3. For the glyph and original value, apply the following neighbor toggles:
   - **g1**: If original value was 0, toggle the cell directly below.
   - **g2**: If original value was 0, toggle the cell directly below.
   - **g3**: If original value was 0, toggle the cell directly to the right.
4. Boundary Handling: Clip changes at board boundaries (e.g., no cell below a bottom row).

## Verification
- Confirm the clicked cell's value has changed via the core toggle.
- Ensure neighbor toggles are applied as per the glyph-specific rules.
- Check that boundary conditions are respected.

## Constraints / Guardrails
- Only affects the clicked cell and its specified neighbors.
- Applies regardless of glyph type.
- Respects board boundaries.
- Neighbor toggles are based on the original value of the clicked cell.
- Delegates cell value flipping to the canonical toggle-cell-value skill.

## Output
- The updated board state with the clicked cell's value flipped and any applicable neighbor toggles
