---
name: flip-cell-value
description: |
  Toggles the clicked cell's value (0→1 or 1→0) using a reusable flip operation
---

# Flip Cell Value

## Purpose
Toggles the clicked cell's value (0→1 or 1→0) without affecting neighbors, using a reusable core operation.

## When to Use
When a cell needs to be flipped independently of its neighbors or glyph-specific rules.

## Inputs / Expected Context
- The cell's current value (0 or 1) before the click.

## Workflow
1. [reuse skill: flip-cell-value | when: cell needs value toggle | provides: atomic flip operation]
2. Check the clicked cell's original value.
3. Toggle the value: 0 becomes 1, 1 becomes 0.
4. Leave all other cells unchanged.

## Verification
- Confirm the clicked cell's value has changed to the opposite state.
- Ensure no other cells were modified.

## Constraints / Guardrails
- Only affects the clicked cell.
- Does not handle neighbor interactions or glyph-specific rules.
- Assumes the clicked cell is within bounds.

## Output
The clicked cell's value is toggled (0→1 or 1→0).
