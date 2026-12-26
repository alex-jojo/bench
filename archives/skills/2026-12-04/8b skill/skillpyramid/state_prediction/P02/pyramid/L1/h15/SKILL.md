---
name: state-prediction-p02-h15
description: |
  Skill for P02: Glyph Transition Rules with toggle-cell reuse
---

# Skill for P02: Glyph Transition Rules

## Purpose
Apply glyph-specific transition rules using the toggle-cell operation to invert clicked cells' states while preserving neighboring cells.

## When to Use
- When a cell with any glyph (g1/g2/g3) is clicked
- When the task requires isolating cell state changes from neighbors

## Inputs / Expected Context
- A 3x3 grid with cells labeled A-I (row-major order)
- Each cell has a value (0 or 1) and a glyph (g1/g2/g3)
- The original board state must be used for simultaneous updates

## Workflow
1. Identify the clicked cell's position (A-I) and current value
2. [reuse skill: toggle-cell | when: cell clicked | provides: state inversion]
3. Apply the change to the board using the original state as the reference

## Verification
- Confirm the clicked cell's value has flipped
- Ensure neighboring cells remain unchanged
- Validate that all updates occur simultaneously

## Constraints / Guardrails
- No boundary-specific effects (edges behave like interior cells)
- No cascading or chained interactions
- Only the clicked cell is modified

## Output
- The clicked cell's value is inverted (0 ↔ 1)
- All other cells remain in their original state
