---
name: toggle-cell
description: |
  Toggles the value of the clicked cell (0 ↔ 1) using a reusable atomic operation
---

# Toggle Cell

## Purpose
Flips the value of the clicked cell between 0 and 1 as a foundational operation.

## When to Use
[reuse skill: toggle-cell | when: cell toggle required | provides: basic flip operation]
When a cell is clicked and requires a basic toggle operation, regardless of glyph or neighbor interactions.

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's position on the board

## Workflow
1. Identify the clicked cell's current value.
2. Flip the value: 0 becomes 1, 1 becomes 0.
3. Leave all other cells unchanged.

## Verification
Confirm the clicked cell's value has been inverted using the original board state.

## Constraints / Guardrails
- Only affects the clicked cell.
- No neighbor interactions are applied.
- Applies simultaneously with other cell updates using the original board state.

## Output
The clicked cell's value is flipped (0 ↔ 1).
