---
name: toggle-cell-value
description: |
  Toggle the value of the clicked cell between 0 and 1
---

# Toggle Cell Value

## Purpose
Flip the state of a single cell (0 ↔ 1) when clicked, forming the base operation shared across all glyph transition rules.

## When to Use
As a foundational operation whenever any cell is clicked, regardless of glyph type or current value.

## Inputs / Expected Context
- The cell's current value (0 or 1) before the click
- The board state before any changes are applied

## Workflow
[reuse skill: toggle-cell-value | when: cell click | provides: value flip]
1. Check the clicked cell's value in the original board state
2. Flip the value: 0 → 1 or 1 → 0
3. Apply the change to the cell using the original board state as reference

## Verification
Confirm the cell's value has changed to the opposite state (0 ↔ 1) while all other cells remain unchanged.

## Constraints / Guardrails
- Only the clicked cell is modified
- Changes are applied simultaneously using the original board state
- No neighbor cells are affected
- Does not trigger chained clicks or additional operations

## Output
The cell's value is flipped (0 ↔ 1) in the board state.
