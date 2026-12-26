---
name: state-prediction-p10-h20
description: |
  Provisional Skill for Instance P10
---

# Provisional Skill for Instance P10

## Purpose
Apply glyph-specific transition rules using the shared [toggle-cell-value] operation as the base mechanism for self-toggle mechanics.

## When to Use
When executing glyph-specific toggle rules for g1, g2, or g3 cells in the P10 instance, based on observed value states and neighbor interactions.

## Inputs / Expected Context
- Current board state with cell values (0 or 1)
- Clicked cell's glyph type (g1, g2, or g3)
- Clicked cell's value before the click (0 or 1)

## Workflow
1. [reuse skill: toggle-cell-value | when: clicking any cell | provides: toggle self value]
2. For **g1** and **g3** cells: Apply only the self-toggle effect from [toggle-cell-value]
3. For **g2** cells:
   - If the clicked cell has value **0**, also toggle its **right neighbor** after the self-toggle
   - If the clicked cell has value **1**, the effect is **unknown** (not observed in this trajectory)

## Verification
- Confirm the clicked cell's value has been toggled via [toggle-cell-value]
- For g2 cells with value 0: Verify the right neighbor's value was also toggled
- Ensure no unintended changes occur to other cells

## Constraints / Guardrails
- Rules apply **only to observed conditions**; unobserved scenarios remain speculative
- Changes are applied simultaneously using the original board state
- No neighbor cells are affected unless explicitly specified for g2 (value 0)
- Does not trigger chained clicks or additional operations

## Output
Board state with updated cell values according to glyph-specific rules and observed interactions
