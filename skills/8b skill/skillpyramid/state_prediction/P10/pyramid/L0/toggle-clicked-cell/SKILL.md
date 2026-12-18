---
name: toggle-clicked-cell
description: |
  Toggles the value of the clicked cell between 0 and 1 using a reusable atomic operation
---

# Toggle Clicked Cell

## Purpose
Inverts the value of the clicked cell (0 ↔ 1) without affecting neighbors. This atomic operation is reused across all glyph-specific transition rules.

## When to Use
- When a cell is clicked and requires value inversion regardless of glyph type
- As a foundational operation for glyph-specific neighbor interactions

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's position on the board (for boundary checks)

## Workflow
1. [reuse skill: toggle-clicked-cell | when: cell clicked | provides: value inversion]
2. Check the clicked cell's current value
3. Flip the value: 0 → 1 or 1 → 0
4. Ensure no neighbor modifications are performed
5. Return the updated value

## Verification
- Confirm the clicked cell's value has been inverted
- Verify no unintended changes to neighboring cells

## Constraints / Guardrails
- Only affects the clicked cell
- Ignores non-existent neighbors (clips at board boundaries)
- Does not trigger chained updates or neighbor-dependent rules

## Output
The toggled value of the clicked cell (0 ↔ 1)
