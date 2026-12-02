---
name: state-prediction-p02-h20
description: |
  Skill for Transition Rules of Glyphs g1, g2, g3 with cell toggling
---

# Skill for Transition Rules of Glyphs g1, g2, g3

## Purpose
Apply glyph-specific cell toggling rules after inverting the clicked cell's state using a shared toggle operation.

## When to Use
- When handling transition rules for glyphs g1, g2, or g3
- After using [reuse skill: toggle-cell | when: cell clicked | provides: state inversion]

## Inputs / Expected Context
- A 3x3 grid with cells labeled A-I (row-major order)
- Each cell has a value (0 or 1) and a glyph (g1/g2/g3)
- The original board state must be used for simultaneous updates

## Workflow
1. [reuse skill: toggle-cell | when: cell clicked | provides: state inversion]
2. For glyph g1:  
   - If original value was 1, toggle cell directly below  
   - If original value was 0, toggle cell directly above  
3. For glyph g2:  
   - Toggle cell to the right  
4. For glyph g3:  
   - If original value was 1, toggle cell to the right and below  
   - If original value was 0, toggle cell to the left and above  
5. Apply all changes simultaneously using the original board state

## Verification
- Confirm the clicked cell's value has flipped  
- Ensure neighboring cells are toggled according to glyph-specific rules  
- Validate that all updates occur simultaneously  

## Constraints / Guardrails
- No boundary-specific effects (edges behave like interior cells)  
- No cascading or chained interactions  
- Only the clicked cell and its neighbors are modified  

## Output
- The clicked cell's value is inverted (0 ↔ 1)  
- Additional cells are toggled according to glyph-specific rules  
- All other cells remain in their original state
