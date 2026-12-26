---
name: state-prediction-p07-h02
description: |
  Applies transition rules for glyphs g1, g2, and g3 using reusable toggle operation
---

# Transition Rules for Glyphs g1, g2, and g3

## Purpose
Applies state transition logic for glyphs g1, g2, and g3 using the foundational [toggle-cell-state](#toggle-cell-state) operation.

## When to Use
- Clicking cells with glyphs g1, g2, or g3
- When state inversion is required for g1/g2 (g3 remains unresolved)

## Inputs / Expected Context
- Cell identifier (A-I)
- Current state (0 or 1) of the cell before the click
- Glyph type (g1/g2/g3) for rule application

## Workflow
1. **For g1/g2**: Invoke [toggle-cell-state](#toggle-cell-state) to flip the clicked cell's state (0 ↔ 1)
   - Example: Clicking a g1 cell with value 0 changes it to 1
   - Example: Clicking a g2 cell with value 1 changes it to 0
2. **For g3**: No rule can be inferred from available data
3. **Boundary Handling**: Clip changes to the board; no chained clicks occur

## Verification
- Confirm g1/g2 cells show state inversion (0 ↔ 1)
- Ensure g3 cells remain unchanged (no rule applied)
- Validate no neighbor modifications occur

## Constraints / Guardrails
- Only affects clicked cell (no neighbor interactions)
- Requires valid cell identifier (A-I)
- Does not handle glyph-specific neighbor rules
- g3 rules remain unresolved without additional data

## Output
- Updated cell state for g1/g2 (0 ↔ 1)
- Unchanged state for g3
- No neighbor modifications

[reuse skill: toggle-cell-state | when: clicking g1/g2 cells | provides: state inversion]
