---
name: state-prediction-p10-h12
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, g3 with Reused Toggle Operation
---

# State-Transition Rules for Glyphs g1, g2, g3

## Purpose
Define glyph-specific state transition rules for g1, g2, and g3, leveraging a reusable toggle operation for the clicked cell.

## When to Use
When applying glyph-specific neighbor interaction rules after toggling the clicked cell's value.

## Inputs / Expected Context
- A board state with cells labeled 0 or 1.
- A clicked cell identified by its position (row, column) and glyph type (g1, g2, g3).

## Workflow
1. Identify the glyph of the clicked button and its original value (0 or 1).
2. [reuse skill: toggle-clicked-cell-value | when: any click | provides: toggles clicked cell's value without affecting neighbors]
3. Apply glyph-specific neighbor interaction rules based on the original clicked cell value:
   - **g1**: If clicked cell was 0, flip the **right neighbor** (if within bounds).
   - **g2**: If clicked cell was 0, flip the **left neighbor** (if within bounds).
   - **g3**: Always flip the **left neighbor** (if within bounds), regardless of original value.
4. Update the board state simultaneously using original values, clipping at boundaries.

## Verification
- Confirm the clicked cell's value was toggled via the reused operation.
- Ensure neighbor modifications align with the glyph-specific rules (e.g., g1 flips right neighbor on 0, g3 flips left neighbor always).

## Constraints / Guardrails
- Does not handle edge cases where neighbor interactions conflict (e.g., boundary clipping).
- Assumes the reused toggle operation is applied before neighbor modifications.

## Output
- Updated board state with the clicked cell toggled and neighbors modified per glyph-specific rules.
