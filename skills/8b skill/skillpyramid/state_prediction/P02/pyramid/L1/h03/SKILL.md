---
name: state-prediction-p02-h03
description: |
  Skill: Glyph-Specific Transition Rules with Shared Toggle Operation
---

# Skill: Glyph-Specific Transition Rules with Shared Toggle Operation

## Purpose
Apply glyph-specific state transitions to cells, using a shared toggle operation as a foundational step.

## When to Use
- When a cell with glyph g1, g2, or g3 is clicked
- When the task requires applying glyph-specific rules after a base toggle

## Inputs / Expected Context
- A 3x3 grid with cells labeled A-I (row-major order)
- Each cell has a value (0 or 1) and a glyph (g1/g2/g3)
- The original board state must be used for simultaneous updates

## Workflow
1. Identify the clicked cell's position (A-I), current value, and glyph
2. [reuse skill: toggle-cell | when: cell is clicked | provides: toggle the cell]
3. If the original value was 1:
   - For **g1**: Toggle the cell directly below (if within bounds)
   - For **g2**: Toggle the cell to the right (if within bounds)
   - For **g3**: Toggle the cell to the right (if within bounds)
4. If the original value was 0:
   - For **g1**: Toggle the cell directly below (if within bounds)
   - For **g2**: Toggle the cell to the right (if within bounds)
   - For **g3**: Toggle the cell to the left (if within bounds)

## Verification
- Confirm the clicked cell's value has flipped via toggle-cell
- Validate glyph-specific neighbor toggles match original value-based rules
- Ensure all updates occur simultaneously using the original board state

## Constraints / Guardrails
- No boundary-specific effects (edges behave like interior cells)
- No cascading or chained interactions
- Only the clicked cell and specified neighbors are modified

## Output
- The clicked cell's value is inverted via toggle-cell
- Glyph-specific neighbor cells are toggled based on original value
- All other cells remain in their original state
