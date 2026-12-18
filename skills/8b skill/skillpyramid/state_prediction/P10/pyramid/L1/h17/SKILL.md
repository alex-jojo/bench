---
name: state-prediction-p10-h17
description: |
  Skill: Button Transition Rules for Glyphs g1, g2, g3 with toggle reuse
---

# Skill: Button Transition Rules for Glyphs g1, g2, g3

## Purpose
Applies glyph-specific transition rules by reusing a foundational toggle operation for clicked cells.

## When to Use
- When handling button transitions for glyphs g1, g2, or g3
- When a cell's value needs to be flipped based on its glyph type

## Inputs / Expected Context
- The clicked cell's glyph (g1/g2/g3)
- The clicked cell's current value (0 or 1)
- The board state before the click
- Neighbor interaction rules (if applicable)

## Workflow
1. Identify the glyph of the clicked button (e.g., g1, g2, g3).  
2. Determine the clicked cell's value before the click.  
3. [reuse skill: toggle-clicked-cell | when: glyph-specific toggle | provides: 0↔1 flip]  
4. Apply the change simultaneously using the original board state.  

## Verification
- Confirm the clicked cell's value has been inverted  
- Ensure no neighboring cells have been modified  
- Validate glyph-specific behavior aligns with observed patterns  

## Constraints / Guardrails
- No neighbor interactions are allowed unless explicitly defined  
- Applies to all glyphs (g1/g2/g3) uniformly  
- Boundary cells are handled by ignoring non-existent neighbors  

## Output
The updated board state with the clicked cell's value toggled according to its glyph type
