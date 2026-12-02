---
name: state-prediction-p08-h16
description: |
  Skill for Glyph Transition Rules using base toggle operation
---

# Skill for Glyph Transition Rules

## Purpose
Apply base cell toggling operation to all glyphs according to their transition rules.

## When to Use
- When handling glyph-specific transition rules that require cell value inversion
- As a composition layer for glyph transition logic

## Inputs / Expected Context
- The cell's current value (0 or 1) before the click
- The cell's position on the 3x3 grid
- The glyph type (g1/g2/g3) of the clicked cell

## Workflow
1. [reuse skill: toggle-cell-value | when: cell is clicked | provides: value inversion]
2. Apply the toggle operation to the clicked cell based on its glyph type
3. Maintain all other cells in their original state
4. Ensure boundary clipping and no chained interactions

## Verification
- Confirm the clicked cell's value has flipped (0 ↔ 1)
- Validate no unintended modifications to other cells
- Ensure boundary cells behave according to clipping rules

## Constraints / Guardrails
- Relies on base toggle operation for value inversion
- Maintains original boundary clipping behavior
- Prevents chained interactions through atomic execution

## Output
The clicked cell's value is inverted (0 ↔ 1) according to its glyph's transition rule
