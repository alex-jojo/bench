---
name: state-prediction-p12-h07
description: |
  Transition Rules for Glyphs in Instance P12 (with cell-flip reuse)
---

# Transition Rules for Glyphs in Instance P12

## Purpose
Define glyph-specific neighbor update rules after reusing the universal cell-flip operation.

## When to Use
When applying glyph-specific transition rules to cells in Instance P12 after clicking any cell.

## Inputs / Expected Context
- Clicked cell's original value (0 or 1)
- Current board state (for neighbor value checks)
- Glyph type of the clicked cell (g1/g2/g3)

## Workflow
1. Identify the glyph of the clicked cell
2. [reuse skill: cell-value-flip | when: any click | provides: toggle clicked cell's value]
3. For g1: Check the cell directly below. If it exists and its original value differs from the clicked cell’s original value, flip it.
4. For g3: Check the cell to the right. If it exists and its original value differs from the clicked cell’s original value, flip it.
5. For g2: No additional changes.

## Verification
Confirm:
- Clicked cell's value was toggled via cell-value-flip
- Neighbor cells were updated according to glyph-specific rules (if applicable)
- No unintended changes occurred to other cells

## Constraints / Guardrails
- Neighbor updates depend on original board state before any clicks
- Only g1 and g3 have neighbor effects; g2 has no additional changes
- Unresolved cases remain as noted in original observations

## Output
Updated board state with clicked cell toggled and applicable neighbor changes
