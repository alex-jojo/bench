---
name: state-prediction-p11-h06
description: |
  Skill for Instance P11 with reusable cell toggle operation
---

# State Prediction for Instance P11

## Purpose
Apply glyph-specific rules for toggling cell values in Instance P11, reusing a shared atomic operation for core toggle behavior.

## When to Use
When executing actions on Instance P11's 3x3 grid with glyphs g1, g2, or g3, where toggling the clicked cell's value is required.

## Inputs / Expected Context
- A 3x3 board state with cells labeled 0 or 1
- A clicked cell identified by its position (A-I)
- Glyph information for the clicked cell (g1, g2, or g3)

## Workflow
1. **Identify the glyph** of the clicked cell.
2. **For all glyphs (g1, g2, g3)**:
   [reuse skill: cell-toggle-self | when: clicked | provides: toggle cell value]
3. **Ignore neighbors** for all glyphs based on observed data.

## Verification
- Confirm the clicked cell's value was toggled (0→1 or 1→0) via the shared operation.
- Ensure no neighboring cells were modified.

## Constraints / Guardrails
- Does not affect neighboring cells.
- Assumes board updates use original values simultaneously.
- g3's behavior when clicked as `1` remains unconfirmed and requires further testing.

## Output
The board state with the clicked cell's value toggled (0↔1) via the shared operation, all other cells unchanged.
