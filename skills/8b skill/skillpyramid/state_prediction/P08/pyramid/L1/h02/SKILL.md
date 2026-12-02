---
name: state-prediction-p08-h02
description: |
  Toggles self on click using canonical cell value inversion
---

# Toggle Self on Click

## Purpose
Invert the value of a clicked cell (0 ↔ 1) using the canonical toggle operation.

## When to Use
- When a cell is clicked and its value needs to be inverted
- As a glyph-agnostic implementation of the base toggle rule

## Inputs / Expected Context
- The cell's current value (0 or 1) before the click
- The cell's position on the 3x3 grid

## Workflow
1. [reuse skill: toggle-cell-value | when: clicking a cell | provides: toggle value]
2. Confirm the clicked cell's value has flipped
3. Ensure no other cells were modified

## Verification
- Confirm the clicked cell's value has flipped
- Ensure no other cells were modified

## Constraints / Guardrails
- Does not affect neighboring cells (per observed trajectory data)
- Clips at board boundaries (no action taken for out-of-bounds cells)
- Does not trigger chained clicks

## Output
The clicked cell's value is inverted (0 ↔ 1)
