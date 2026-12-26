---
name: cell-toggle
description: |
  Toggle the clicked cell's value between 0 and 1
---

# Cell Toggle Operation

## Purpose
Flip the value of the clicked cell (0 ↔ 1) regardless of glyph type or current state

## When to Use
Whenever any cell is clicked, as a fundamental operation that all glyph-specific rules build upon

## Inputs / Expected Context
- Current board state with cell values (0 or 1)
- Identification of the clicked cell's position

## Workflow
[reuse skill: cell-toggle | when: cell click | provides: base value inversion]
1. Identify the clicked cell's current value (0 or 1)
2. Flip the value: 0 → 1 or 1 → 0
3. Apply the change to the cell's state
4. Clip changes at board boundaries (no out-of-bounds modifications)
5. Apply all changes simultaneously using the original board state

## Verification
Confirm that the cell's value has been inverted (0 became 1 or 1 became 0) without affecting any other cells

## Constraints / Guardrails
- Only the clicked cell is modified
- No neighbor cells are affected
- Boundary conditions are respected (no wrap-around)
- Changes are applied simultaneously using original state

## Output
The cell's value is inverted (0 ↔ 1) in the board state
