---
name: state-prediction-p08-h18
description: |
  Skill for P08: Glyph Transition Rules with Base Toggle Operation
---

# Skill for P08: Glyph Transition Rules with Base Toggle Operation

## Purpose
Define glyph-specific transition rules based on the clicked cell's value, using a shared toggle operation for core functionality.

## When to Use
- When applying glyph transition rules for g1, g2, or g3
- After confirming the clicked cell's value (0 or 1)
- As part of state prediction for the 3x3 grid

## Inputs / Expected Context
- The cell's current value (0 or 1) before the click
- The cell's position on the 3x3 grid
- The glyph type (g1, g2, or g3) of the clicked cell

## Workflow
1. [reuse skill: toggle-cell-value | when: cell value needs inversion | provides: 0 ↔ 1 flip]
2. Identify the glyph of the clicked cell (g1, g2, or g3)
3. Check the cell's value before the click (0 or 1)
4. Apply glyph-specific rules:
   - If **0**: Toggle the cell's value **and** its adjacent neighbors (up, down, left, right)
   - If **1**: Toggle the cell's value **only**
5. Apply all changes simultaneously using the original board state
6. Clip at boundaries: Do not toggle cells outside the 3x3 grid

## Verification
- Confirm the clicked cell's value has flipped via the base toggle operation
- Ensure neighbor toggles match the glyph's specific rules
- Validate no unintended modifications to other cells

## Constraints / Guardrails
- Relies on the canonical toggle-cell-value skill for core inversion
- Preserves boundary clipping and no chained clicks
- Glyph-specific neighbor rules remain independent

## Output
The clicked cell's value is inverted (0 ↔ 1) with glyph-specific neighbor modifications as defined
