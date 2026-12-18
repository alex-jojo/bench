---
name: toggle-cell-value
description: |
  Toggles the clicked cell's value (0↔1) without affecting neighbors
---

# Toggle Cell Value

## Purpose
Flips the value of the clicked cell between 0 and 1. This is the foundational operation shared across all glyph-specific transition rules.

## When to Use
- When a button is clicked and the task requires flipping the cell's value
- As the base operation for all glyph-specific transition rules

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph (g1, g2, or g3)
- The board state before the click

## Workflow
1. Identify the clicked cell's glyph and value
2. Flip the cell's value (0 becomes 1, 1 becomes 0)
3. Leave all neighboring cells unchanged
4. Apply the change simultaneously using the original board state

## Verification
- Confirm the clicked cell's value has changed
- Ensure neighboring cells remain unaffected

## Constraints / Guardrails
- Only affects the clicked cell
- Does not modify neighboring cells
- Applies regardless of glyph type
- Respects board boundaries (no changes for out-of-bound neighbors)

## Output
- The updated board state with the clicked cell's value flipped

[reuse skill: toggle-cell-value | when: cell toggle required | provides: value inversion]
