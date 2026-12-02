---
name: state-prediction-p08-h05
description: |
  Applies the fundamental cell toggle operation to any glyph-based rule
---

# Skill: Glyph-Neutral Cell Toggle Application

## Purpose
Execute the base "toggle cell value" operation as the foundation for all glyph-specific transition rules.

## When to Use
- When applying toggle rules to cells with any glyph (g1/g2/g3)
- As the implementation layer for glyph-specific transition logic

## Inputs / Expected Context
- The cell's current value (0 or 1) before the click
- The cell's position on the 3x3 grid
- The glyph type (g1/g2/g3) for contextual rule application

## Workflow
1. **Identify Glyph**: Determine the glyph of the clicked cell (g1/g2/g3)
2. **[reuse skill: toggle-cell-value | when: cell is clicked | provides: value inversion]**

## Verification
- Confirm the clicked cell's value has flipped
- Ensure no other cells were modified
- Validate that boundary clipping constraints were respected

## Constraints / Guardrails
- Requires prior confirmation of cell value state
- Maintains neighbor isolation as per observed behavior
- Clips at board boundaries (no action taken for out-of-bounds cells)
- Does not trigger chained clicks

## Output
The clicked cell's value is inverted (0 ↔ 1) while maintaining all other grid state integrity
