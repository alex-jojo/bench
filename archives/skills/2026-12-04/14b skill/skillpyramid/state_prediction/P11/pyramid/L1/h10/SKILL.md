---
name: state-prediction-p11-h10
description: |
  Skill for Instance P11 with shared toggle operation
---

# State Prediction for Instance P11

## Purpose
Predict and apply cell value changes based on glyph-specific rules, leveraging a shared toggle operation for core behavior.

## When to Use
When interacting with Instance P11's 3×3 grid, where clicking cells with glyphs g1, g2, or g3 may trigger value changes.

## Inputs / Expected Context
- A 3×3 grid with cells labeled A-I, each having a glyph (g1, g2, g3) and a value (0 or 1).
- A click event on a specific cell (e.g., A, B, C, etc.).

## Workflow
1. Identify the clicked cell's glyph and current value.
2. [reuse skill: cell-toggle | when: any cell click | provides: toggle clicked cell's value (0 ↔ 1)]
3. Apply the toggle operation to the clicked cell only, using the original board state for simultaneous updates.
4. For glyphs g1 and g2, note that observed behavior may have conditional triggers (see constraints).

## Verification
- Confirm only the clicked cell's value has changed.
- Verify the new value is the inverse of the original (0 ↔ 1) via cell-toggle.

## Constraints / Guardrails
- **g3**: Always toggles (0 ↔ 1) via cell-toggle.
- **g1**: Observed toggling only when clicked cell is 1 (untested for 0).
- **g2**: Observed toggling only when clicked cell is 0 (untested for 1).
- No neighbor effects or chained clicks are triggered.

## Output
The clicked cell's value is toggled (0 ↔ 1) using the cell-toggle operation, with no changes to other cells.
