---
name: state-prediction-p08-h18
description: |
  Skill for P08: Transition Rules for Glyphs g1, g2, g3 with core toggle operation
---

# Transition Rules for Glyphs g1, g2, g3

## Purpose
Applies glyph-specific transition rules for P08, reusing the foundational `toggle-cell-value` operation for cell flipping.

## When to Use
- When handling transition rules for glyphs g1, g2, or g3 in P08
- After verifying the clicked cell's original value and glyph

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph (g1, g2, or g3)
- The board state before the click
- The original value of the clicked cell

## Workflow
1. **For g1**:
   - [reuse skill: toggle-cell-value | when: clicked cell is g1 | provides: toggle cell value]
   - If the original value was **0**, flip the **down neighbor** (if exists).
   - If the original value was **1**, leave neighbors unchanged.
2. **For g2**:
   - [reuse skill: toggle-cell-value | when: clicked cell is g2 | provides: toggle cell value]
   - If the original value was **1**, leave neighbors unchanged.
   - If the original value was **0**, no change.
3. **For g3**:
   - [reuse skill: toggle-cell-value | when: clicked cell is g3 | provides: toggle cell value]
   - If the original value was **1**, leave neighbors unchanged.
   - If the original value was **0**, no change.

## Verification
- Confirm the clicked cell's value has changed according to the glyph-specific rules
- Ensure neighboring cells are modified only as specified
- Validate that the board state is updated using the original values

## Constraints / Guardrails
- Only affects the clicked cell and specified neighbors
- Respects board boundaries (no changes for out-of-bounds neighbors)
- Requires the `toggle-cell-value` skill to handle core value flipping
- Does not modify neighboring cells unless explicitly specified

## Output
- The updated board state with glyph-specific changes applied
