---
name: cell-self-toggle
description: |
  Toggle the clicked cell's value (0↔1) without affecting neighbors.
---

# Cell Self-Toggle

## Purpose
Flip the value of a single cell (0 to 1 or 1 to 0) when clicked, regardless of its initial state or glyph type.

## When to Use
When a cell is clicked and the rule specifies that only the clicked cell should toggle its value, with no neighbor interactions.

## Inputs / Expected Context
- The current value of the clicked cell (0 or 1)
- Confirmation that neighbor cells should remain unchanged

## Workflow
1. Check the value of the clicked cell before the click.
2. [reuse skill: cell-self-toggle | when: cell is clicked | provides: toggle value]
3. Invert the value (0 → 1 or 1 → 0).
4. Apply the change to the clicked cell only.
5. Use the original board state for simultaneous updates.

## Verification
Confirm that only the clicked cell's value has changed, and all other cells remain in their pre-click state.

## Constraints / Guardrails
- Does not affect neighboring cells
- Assumes no glyph-specific behavior beyond value inversion
- Requires explicit delegation from higher-level skills that handle glyph-specific rules

## Output
The clicked cell's value is flipped (0↔1), with all other cells unchanged.
