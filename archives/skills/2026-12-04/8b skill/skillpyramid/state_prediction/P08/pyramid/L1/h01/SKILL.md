---
name: state-prediction-p08-h01
description: |
  Skill for P08: Board Transition Rules with Toggle Reuse
---

# Skill for P08: Board Transition Rules

## Purpose
Apply glyph-specific transition rules using a reusable toggle operation.

## When to Use
- When handling cell transitions for P08 instance
- As a base skill for glyph-specific rule implementations

## Inputs / Expected Context
- The cell's current value (0 or 1) before the click
- The cell's position on the 3x3 grid
- The glyph type (g1, g2, or g3) of the clicked cell

## Workflow
1. **Identify Glyph**: Determine the glyph of the clicked cell (g1, g2, or g3).
2. **Check Value**: Note the cell's value (0 or 1) before the click.
3. [reuse skill: toggle-cell-value | when: clicking a cell | provides: toggle value]
4. **No Neighboring Changes**: Ensure no other cells are modified.

## Verification
- Confirm the clicked cell's value has flipped
- Ensure no other cells were modified
- Validate the operation matches the glyph-specific rule

## Constraints / Guardrails
- Does not affect neighboring cells (per observed trajectory data)
- Clips at board boundaries (no action taken for out-of-bounds cells)
- Does not trigger chained clicks

## Output
The clicked cell's value is inverted (0 ↔ 1) according to its glyph-specific rule
