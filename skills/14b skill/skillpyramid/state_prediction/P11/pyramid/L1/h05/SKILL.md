---
name: state-prediction-p11-h05
description: |
  Skill for Instance P11 with shared cell-toggle capability
---

# Skill for Instance P11

## Purpose
Apply glyph-specific toggle rules for Instance P11, delegating the core cell toggle operation to a shared atomic skill.

## When to Use
When interacting with the 3×3 grid for Instance P11, following glyph-specific rules for toggling cell values.

## Inputs / Expected Context
- A 3×3 grid with cells containing values 0 or 1.
- A click event on a specific cell identified by its position (A-I).

## Workflow
1. Identify the clicked cell's glyph (g1, g2, or g3) and current value (0 or 1).
2. Apply glyph-specific rules:
   - **g1**: If the cell is 0, [reuse skill: cell-toggle | when: g1 clicked with 0 | provides: toggle clicked cell] and toggle the cell directly below (if within bounds).
   - **g2**: If the cell is 1, [reuse skill: cell-toggle | when: g2 clicked with 1 | provides: toggle clicked cell].
   - **g3**: If the cell is 0, [reuse skill: cell-toggle | when: g3 clicked with 0 | provides: toggle clicked cell].
3. Apply all changes simultaneously using the original board state before the click.
4. Clip changes at board boundaries, leaving other cells unchanged.

## Verification
- Confirm that only the clicked cell (and any additional cells per glyph rules) are toggled.
- Verify that the new value of the clicked cell is the inverse of its original value (0 ↔ 1).
- Ensure no chained clicks or unintended neighbor effects occur beyond glyph-specific rules.

## Constraints / Guardrails
- Do not modify cells outside the 3×3 grid.
- Do not trigger additional operations beyond those explicitly defined for each glyph.
- For g1, ensure the "directly below" toggle is applied only if the target cell exists within bounds.

## Output
The clicked cell's value is toggled (0 ↔ 1) using the shared `cell-toggle` skill, with additional glyph-specific toggles applied as per rules.
