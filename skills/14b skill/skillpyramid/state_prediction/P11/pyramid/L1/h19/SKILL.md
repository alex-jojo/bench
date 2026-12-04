---
name: state-prediction-p11-h19
description: |
  Skill for Instance P11 with reused cell toggle operation
---

# State Prediction for Instance P11

## Purpose
Apply glyph-specific transition rules for Instance P11, leveraging the core cell-toggle operation for base value inversion.

## When to Use
When executing transitions for Instance P11's 3×3 grid based on glyph-specific rules (g1, g3) and observed behavior patterns.

## Inputs / Expected Context
- A 3×3 grid with cells containing values 0 or 1
- A click event on a specific cell identified by its position (A-I)
- Glyph-specific transition rules for g1 and g3

## Workflow
1. [reuse skill: cell-toggle | when: any cell click | provides: toggle clicked cell's value]
2. For **g1** buttons:
   - Check original value of clicked cell
   - If value was **1**, apply cell-toggle to clicked cell and separately toggle cell directly below (if in bounds)
3. For **g3** buttons:
   - Check original value of clicked cell
   - If value was **1**, apply cell-toggle to clicked cell and separately toggle cell to the right (if in bounds)
4. For **g2** buttons:
   - No observations available to define transition rules

## Verification
- Confirm cell-toggle correctly inverts clicked cell's value
- For g1/g3 rules, verify additional neighbor toggles match observed patterns
- Ensure no unintended changes to other cells

## Constraints / Guardrails
- Only apply neighbor toggles when original value was 1
- Respect grid boundaries for neighbor operations
- Do not trigger chained clicks or additional operations

## Output
- Updated grid state reflecting:
  - Clicked cell's value inversion (via cell-toggle)
  - Optional neighbor toggles for g1/g3 when original value was 1
