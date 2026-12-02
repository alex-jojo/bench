---
name: state-prediction-p02-h11
description: |
  Skill: Apply glyph-specific state transitions using a foundational cell toggle operation
---

# Skill: Transition Rules for Glyphs g1, g2, g3

## Purpose
Apply glyph-specific state transitions based on a foundational cell toggle operation.

## When to Use
- When a cell with any glyph (g1/g2/g3) is clicked
- When the task requires glyph-specific state transformations

## Inputs / Expected Context
- A 3x3 grid with cells labeled A-I (row-major order)
- Each cell has a value (0 or 1) and a glyph (g1/g2/g3)
- The original board state must be used for simultaneous updates

## Workflow
1. Identify the clicked cell's position (A-I), current value, and glyph
2. [reuse skill: toggle-cell | when: cell is clicked | provides: toggle the cell]
3. Apply glyph-specific transformations:
   - **For g1**: Toggle the cell directly below
   - **For g2**: No additional toggles
   - **For g3**: Toggle the cell to the left
4. Apply all changes using the original state as the reference

## Verification
- Confirm the clicked cell's value has flipped via toggle-cell
- Validate glyph-specific toggles (below for g1, left for g3)
- Ensure all updates occur simultaneously with original state

## Constraints / Guardrails
- No boundary-specific effects (edges behave like interior cells)
- No cascading or chained interactions
- Glyph-specific rules override base toggle-cell behavior

## Output
- The clicked cell's value is inverted (0 ↔ 1) via toggle-cell
- Glyph-specific toggles modify adjacent cells as defined
- All other cells remain in their original state
