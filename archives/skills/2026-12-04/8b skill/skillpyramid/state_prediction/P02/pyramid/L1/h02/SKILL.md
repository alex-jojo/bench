---
name: state-prediction-p02-h02
description: |
  Skill for Transition Rules of Glyphs g1, g2, g3 with toggle-cell reuse
---

# Skill for Transition Rules of Glyphs g1, g2, g3

## Purpose
Apply glyph-specific transition rules using a reusable toggle-cell operation for cell state changes.

## When to Use
- When handling cell interactions with glyphs g1, g2, or g3
- When the task requires glyph-specific state transitions

## Inputs / Expected Context
- A 3x3 grid with cells labeled A-I (row-major order)
- Each cell has a value (0 or 1) and a glyph (g1/g2/g3)
- The original board state must be used for simultaneous updates

## Workflow
1. Identify the clicked cell's position (A-I) and current value
2. Determine the glyph type (g1, g2, or g3)
3. For **g1**:
   [reuse skill: toggle-cell | when: g1 cell clicked | provides: cell toggle]
   - Toggle the clicked cell's value
4. For **g2/g3**:
   - Check if the clicked cell is 1
   - If yes: 
     [reuse skill: toggle-cell | when: g2/g3 cell is 1 | provides: cell toggle]
     - Toggle the clicked cell's value
     - Toggle the right neighbor's value (if within bounds)
   - If no: 
     - Leave the cell and neighbors unchanged
5. Apply all changes using the original state as the reference

## Verification
- Confirm g1 cells toggle their value
- Confirm g2/g3 cells toggle themselves and right neighbors when value is 1
- Ensure neighboring cells are only modified when specified
- Validate that all updates occur simultaneously

## Constraints / Guardrails
- No boundary-specific effects (edges behave like interior cells)
- No cascading or chained interactions
- Only the clicked cell and its right neighbor are modified for g2/g3
- The toggle-cell operation is used as a foundational step

## Output
- g1 cells: Value flipped (0 ↔ 1)
- g2/g3 cells: Value flipped and right neighbor flipped if original value was 1
- All other cells remain unchanged
