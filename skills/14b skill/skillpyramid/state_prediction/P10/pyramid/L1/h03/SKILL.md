---
name: state-prediction-p10-h03
description: |
  Skill for Instance P10 with atomic toggle reuse
---

# Skill for Instance P10

## Purpose
Provide cell-value prediction for Instance P10 using a reusable atomic toggle operation for g1/g2 and glyph-specific rules for g3.

## When to Use
When predicting board state changes after clicking cells in Instance P10's 3x3 grid, following glyph-specific toggle rules.

## Inputs / Expected Context
- A 3x3 grid with cells labeled 0 or 1
- Clicked cell identified by position (A-I) and glyph (g1/g2/g3)
- Original board state before click

## Workflow
1. Identify clicked cell's glyph and original value (0/1)
2. If glyph is g1 or g2:
   [reuse skill: toggle-clicked-cell-value | when: cell is clicked | provides: toggle cell value]
3. If glyph is g3:
   - If original value is 0:
     a. [reuse skill: toggle-clicked-cell-value | when: cell is clicked | provides: toggle cell value]
     b. Toggle left neighbor (if within bounds) using original board state
   - If original value is 1: behavior is undefined (no evidence)
4. Apply changes simultaneously using original board state
5. Clip at board boundaries, leave other cells unchanged

## Verification
- Confirm only the clicked cell (and left neighbor for g3-0) changed
- Ensure no chained effects or unintended neighbor modifications
- Validate boundary cases (e.g., clicking A affects only itself)

## Constraints / Guardrails
- Does not handle g3-1 behavior (unobserved)
- Assumes left neighbor exists for g3-0; clipping applies at grid edges
- Only applies to Instance P10's specific glyph rules

## Output
- Updated board state with changes applied according to glyph-specific rules
- Unresolved cases explicitly noted for g3-1
