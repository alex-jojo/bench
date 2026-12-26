---
name: state-prediction-p10-h19
description: |
  Skill for Instance P10
---

# Skill for Instance P10

## Purpose
Apply universal toggle behavior for all glyphs (g1, g2, g3) using a reusable atomic operation.

## When to Use
When any cell (g1, g2, or g3) is clicked, and the goal is to toggle its value (0 ↔ 1) without affecting neighbors.

## Inputs / Expected Context
- A board state with cells labeled 0 or 1.
- A clicked cell identified by its position (row, column) and glyph type (g1, g2, g3).

## Workflow
1. [reuse skill: toggle-clicked-cell-value | when: any cell click | provides: single-cell value toggle]
2. Confirm the clicked cell's original value (0 or 1) from the pre-click board state.
3. Apply the toggle operation via the shared skill, ensuring no neighboring cells are modified.
4. Update the board state with the flipped value of the clicked cell.

## Verification
- Confirm that only the clicked cell's value has changed.
- Ensure no neighboring cells were modified.
- Validate consistency with the universal toggle rule across all glyphs.

## Constraints / Guardrails
- Relies on the shared skill for core toggle logic; does not handle neighbor interactions.
- Only applies to single-cell toggling; does not support glyph-specific neighbor rules.

## Output
- Updated board state with the clicked cell's value flipped (0 ↔ 1). No other changes.
