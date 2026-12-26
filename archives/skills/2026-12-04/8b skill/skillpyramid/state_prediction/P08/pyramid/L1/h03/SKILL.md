---
name: state-prediction-p08-h03
description: |
  Apply cell value toggling using a reusable base operation for all glyphs
---

# Provisional Skill for Instance P08

## Purpose
Apply cell value toggling using a reusable base operation for all glyphs

## When to Use
- When executing the core toggle operation for any glyph
- As the foundational action for all glyph-specific transition rules

## Inputs / Expected Context
- The cell's current value (0 or 1) before the click
- The cell's position on the 3x3 grid

## Workflow
1. [reuse skill: toggle-cell-value | when: cell is clicked | provides: toggle value]
2. Verify the clicked cell's value has flipped
3. Confirm no other cells were modified
4. Handle boundary conditions by clipping at edges

## Verification
- Confirm the clicked cell's value has flipped
- Ensure no other cells were modified

## Constraints / Guardrails
- Does not affect neighboring cells (per observed trajectory data)
- Clips at board boundaries (no action taken for out-of-bounds cells)
- Does not trigger chained clicks

## Output
The clicked cell's value is inverted (0 ↔ 1)
