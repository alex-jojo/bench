---
name: state-prediction-p02-h12
description: |
  Applies glyph-specific toggling rules using a shared toggle-cell operation for consistent state transitions
---

# Skill: Glyph-Specific Toggle

## Purpose
Applies glyph-specific toggling rules using a shared toggle-cell operation for consistent state transitions.

## When to Use
- When a cell with any glyph (g1/g2/g3) is clicked
- When the task requires glyph-specific toggling beyond basic cell inversion

## Inputs / Expected Context
- A 3x3 grid with cells labeled A-I (row-major order)
- Each cell has a value (0 or 1) and a glyph (g1/g2/g3)
- The original board state must be used for simultaneous updates

## Workflow
1. Identify the clicked cell's position (A-I), glyph, and original value
2. [reuse skill: toggle-cell | when: cell is clicked | provides: toggle cell]
3. If the glyph is **g1** and original value was **1**, toggle the cell directly below (if within bounds)
4. For **g3**, if original value was **0**, no additional action is needed (already handled by toggle-cell)
5. For **g2**, no additional actions are required

## Verification
- Confirm the clicked cell's value has flipped
- Ensure neighboring cells remain unchanged
- Validate that all updates occur simultaneously
- Check for g1-specific below-cell toggling when applicable

## Constraints / Guardrails
- No boundary-specific effects (edges behave like interior cells)
- No cascading or chained interactions
- Only the clicked cell and its direct below cell (for g1) are modified
- Glyph-specific rules override basic toggle behavior

## Output
- The clicked cell's value is inverted (0 ↔ 1)
- Additional toggles for g1 cells (below) when original value was 1
- All other cells remain in their original state
