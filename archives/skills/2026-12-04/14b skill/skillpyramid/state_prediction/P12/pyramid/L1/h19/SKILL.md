---
name: state-prediction-p12-h19
description: |
  Skill for Instance P12 with reused cell-toggle operation
---

# State Prediction for Instance P12

## Purpose
Predict board state transitions for Instance P12 using glyph-specific rules with shared self-toggle capability

## When to Use
When executing transitions on Instance P12's 3x3 grid with observed glyph behaviors

## Inputs / Expected Context
- Current board state with cell values (0 or 1)
- Identification of the clicked cell's position and glyph type
- Knowledge of glyph-specific neighbor rules

## Workflow
1. Identify the clicked cell's position, glyph type, and current value
2. For **g1** cells:
   - If value is 1: [reuse skill: cell-toggle | when: cell clicked | provides: self-toggle] and toggle the cell directly below (clip at board boundaries)
3. For **g2** cells:
   - If value is 1: [reuse skill: cell-toggle | when: cell clicked | provides: self-toggle] and toggle the cell to the left (clip at board boundaries)
   - If value is 0: [reuse skill: cell-toggle | when: cell clicked | provides: self-toggle] and toggle the cell above (clip at board boundaries)
4. For **g3** cells:
   - Insufficient evidence to determine a definitive rule
   - Only one observed transition: [reuse skill: cell-toggle | when: cell clicked | provides: self-toggle] (no neighbor effects confirmed)

## Verification
- For **g1** and **g2**: Confirm that the clicked cell was toggled (via cell-toggle) and the specified neighbor was toggled
- For **g3**: Confirm that the clicked cell was toggled (via cell-toggle) with no unintended changes

## Constraints / Guardrails
- Only the clicked cell and its specified neighbor (if applicable) are modified
- Boundary conditions are respected (no wrap-around)
- Changes are applied simultaneously using original state
- **g3** behavior remains uncertain - avoid assumptions beyond observed transition

## Output
Board state with updated cell values according to glyph-specific rules, with self-toggle handled by cell-toggle skill
