---
name: state-prediction-p08-h13
description: |
  Applies the base toggle operation to any glyph cell (g1/g2/g3) as the core rule for all glyphs
---

# Button Toggle Rule for Glyphs g1, g2, and g3

## Purpose
Apply the fundamental cell toggle operation to any glyph button (g1/g2/g3) as the core rule for all glyphs.

## When to Use
- When a cell with glyph g1, g2, or g3 is clicked
- As the base operation for all glyph-specific transition rules

## Inputs / Expected Context
- The cell's current value (0 or 1) before the click
- The cell's position on the 3x3 grid
- The glyph type (g1/g2/g3) of the clicked button

## Workflow
1. [reuse skill: toggle-cell-value | when: cell is clicked | provides: value toggle]
2. Confirm the clicked cell's value has flipped (0 ↔ 1)
3. Ensure no other cells were modified

## Verification
- Confirm the clicked cell's value has flipped
- Ensure no other cells were modified

## Constraints / Guardrails
- Does not affect neighboring cells (per observed trajectory data)
- Clips at board boundaries (no action taken for out-of-bounds cells)
- Does not trigger chained clicks

## Output
The clicked cell's value is inverted (0 ↔ 1) regardless of glyph type
