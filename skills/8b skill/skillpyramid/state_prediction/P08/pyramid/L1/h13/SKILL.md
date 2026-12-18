---
name: state-prediction-p08-h13
description: |
  Skill for P08: Transition Rules for Glyphs g1, g2, and g3 using shared toggle operation
---

# Toggle Glyph Transition Rules

## Purpose
Applies glyph-agnostic value flipping to cells with g1, g2, or g3 glyphs using the shared toggle-cell-value operation.

## When to Use
- When a cell with glyph g1, g2, or g3 is clicked
- As a composition layer for glyph-specific transition logic

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph (g1, g2, or g3)
- The board state before the click

## Workflow
[reuse skill: toggle-cell-value | when: clicking a cell | provides: flips the clicked cell's value]
1. Apply the toggle operation to the clicked cell regardless of glyph type
2. Leave all neighboring cells unchanged
3. Apply changes simultaneously using the original board state

## Verification
- Confirm the clicked cell's value has changed
- Ensure neighboring cells remain unaffected
- Validate the operation works for all glyph types (g1, g2, g3)

## Constraints / Guardrails
- Only affects the clicked cell
- Does not modify neighboring cells
- Applies regardless of glyph type
- Respects board boundaries (no changes for out-of-bounds neighbors)

## Output
- The updated board state with the clicked cell's value flipped
