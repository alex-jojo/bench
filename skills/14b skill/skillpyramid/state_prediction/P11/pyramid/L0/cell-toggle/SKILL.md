---
name: cell-toggle
description: |
  Toggle the clicked cell's value between 0 and 1 without affecting neighbors.
---

# Cell Toggle Operation

## Purpose
Invert the value of the clicked cell (0 ↔ 1) regardless of its initial state. This operation applies to all glyphs (g1, g2, g3) and affects only the clicked cell.

## When to Use
Whenever any cell is clicked, regardless of its glyph or current value (0 or 1).

## Inputs / Expected Context
- A board with cells containing values 0 or 1.
- A click event on a specific cell (identified by its position in the 3×3 grid).

## Workflow
1. Check the current value of the clicked cell (0 or 1).
2. [reuse skill: cell-toggle | when: cell clicked | provides: toggle value]
3. Apply the change only to the clicked cell.
4. Ensure changes are applied simultaneously using the original board state before the click.

## Verification
- Confirm that only the clicked cell's value has changed.
- Verify that the new value is the inverse of the original value (0 ↔ 1).

## Constraints / Guardrails
- Do not modify neighboring cells.
- Do not trigger chained clicks or additional operations.
- Boundary clipping: Only modify cells within the 3×3 grid.

## Output
The clicked cell's value is toggled (0 ↔ 1), with no changes to other cells.
