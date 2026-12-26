---
name: state-prediction-p10-h20
description: |
  Skill for Instance P10
---

# Skill for Instance P10

## Purpose
Apply glyph-specific rules for toggling cell values and neighbor interactions on a 3x3 board.

## When to Use
When executing a sequence of button clicks on a 3x3 grid with glyphs g1, g2, g3, following their defined toggle rules.

## Inputs / Expected Context
- A 3x3 board with cells labeled 0 or 1.
- A sequence of button clicks identified by their position (row, column) and glyph type.

## Workflow
1. For **g1** and **g3** buttons:
   [reuse skill: toggle-clicked-cell-value | when: button clicked | provides: toggle cell value (0 ↔ 1) without affecting neighbors]
2. For **g2** buttons:
   a. [reuse skill: toggle-clicked-cell-value | when: button clicked | provides: toggle cell value (0 ↔ 1) without affecting neighbors]
   b. If the original value of the clicked **g2** cell was **0**, also toggle its **right neighbor** (if in bounds).

## Verification
- Confirm that **g1** and **g3** toggles only affect the clicked cell (verified via [reuse skill: toggle-clicked-cell-value]).
- For **g2**, verify the clicked cell is toggled (via reuse), and the right neighbor is toggled only when the original value was 0.

## Constraints / Guardrails
- Neighbor interactions only apply to **g2** when the original value was 0.
- Right neighbor toggles are clipped at board boundaries (no out-of-bounds changes).
- **g2** behavior for original value 1 remains untested and undefined.

## Output
- Updated board state reflecting toggles per glyph-specific rules.
