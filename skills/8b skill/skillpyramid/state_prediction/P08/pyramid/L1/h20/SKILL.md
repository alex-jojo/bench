---
name: state-prediction-p08-h20
description: |
  Skill: Transition Rules for Glyphs g1, g2, g3 using shared toggle operation
---

# Transition Rules for Glyphs g1, g2, g3

## Purpose
Applies glyph-specific transition rules by reusing the foundational toggle-cell-value operation for cell value flipping.

## When to Use
- When a button with glyph g1, g2, or g3 is clicked
- As part of state prediction tasks requiring glyph-specific behavior

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph (g1, g2, or g3)
- The board state before the click

## Workflow
1. **Identify the Glyph:** Determine the glyph of the clicked button (e.g., g1, g2, or g3).  
2. **Trigger Toggle:** [reuse skill: toggle-cell-value | when: g1/g2/g3 cell clicked | provides: cell toggle]  
3. **No Neighbor Changes:** Neighboring cells remain unaffected as per the base operation.  

## Verification
- Confirm the clicked cell's value has changed
- Ensure neighboring cells remain unaffected

## Constraints / Guardrails
- Only affects the clicked cell
- Does not modify neighboring cells
- Applies regardless of glyph type
- Respects board boundaries (no changes for out-of-bounds neighbors)

## Output
- The updated board state with the clicked cell's value flipped
