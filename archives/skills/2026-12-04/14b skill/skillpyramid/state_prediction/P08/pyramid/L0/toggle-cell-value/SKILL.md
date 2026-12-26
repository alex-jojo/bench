---
name: toggle-cell-value
description: |
  Toggle the clicked cell's value between 0 and 1
---

# Toggle Cell Value Operation

## Purpose
Flip the binary state of the clicked cell (0 ↔ 1) without affecting neighboring cells

## When to Use
Whenever any glyph cell is clicked, as a base operation before applying glyph-specific neighbor rules

## Inputs / Expected Context
- Current cell value (0 or 1)
- No prior context required beyond the cell's current state

## Workflow
1. Check the cell's current value
2. Invert the value (0 → 1 or 1 → 0)
3. Apply the change to the cell using the original board state

## Verification
Confirm the cell's value has been flipped (0 becomes 1, 1 becomes 0)

## Constraints / Guardrails
- Only affects the clicked cell itself
- Does not trigger neighbor changes or chained operations
- Operates on the original board state before any other changes

## Output
The cell's value is inverted (0 ↔ 1)
