---
name: state-prediction-p10-h03
description: |
  Skill for Transition Rules of Glyphs g1, g2, g3 with reused toggle operation
---

# Skill for Transition Rules of Glyphs g1, g2, g3

## Purpose
Applies glyph-specific transition rules for g1, g2, and g3, reusing a foundational toggle operation for clicked cells.

## When to Use
- When handling state transitions for glyphs g1, g2, or g3
- As part of a broader state prediction workflow

## Inputs / Expected Context
- The clicked cell's glyph (g1/g2/g3)
- The clicked cell's current value (0 or 1)
- The board state before the click

## Workflow
1. Identify the clicked cell's glyph (g1, g2, or g3)
2. Determine the clicked cell's value before the click
3. [reuse skill: toggle-clicked-cell | when: clicked cell is g1/g2/g3 | provides: toggle cell value]
4. Apply glyph-specific neighbor rules based on the glyph and value:
   - For **g1 (0)**: Flip the clicked cell (already handled by toggle)  
   - For **g2 (0)**: Flip the right neighbor  
   - For **g3 (0)**: Flip the left and down neighbors  
   - For **g1 (1)**: Flip the up neighbor  
   - For **g2 (1)**: Flip the left neighbor  
   - For **g3 (1)**: Flip the up and right neighbors
5. Handle boundaries by ignoring non-existent neighbors
6. Apply all changes simultaneously using the original board state

## Verification
- Confirm the clicked cell's value has been toggled
- Validate neighbor modifications match glyph-specific rules
- Ensure boundary cells are handled correctly

## Constraints / Guardrails
- No neighbor interactions are allowed beyond glyph-specific rules
- Applies to all glyphs (g1/g2/g3) uniformly
- Boundary cells are handled by ignoring non-existent neighbors

## Output
The updated board state with toggled cell and glyph-specific neighbor modifications
