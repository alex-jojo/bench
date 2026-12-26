---
name: state-prediction-p12-h20
description: |
  Skill for Instance P12 with shared toggle operation
---

# State Prediction for Instance P12

## Purpose
Predict and apply cell state transitions for Instance P12 using glyph-specific rules with a shared toggle operation

## When to Use
For solving Instance P12 puzzles where cell values (0/1) must be toggled based on glyph type, current value, and position

## Inputs / Expected Context
- Current board state with cell values (0 or 1)
- Identification of the clicked cell's position and glyph type
- Knowledge of glyph-specific transition rules

## Workflow
1. Identify the clicked cell's glyph type, position, and current value
2. [reuse skill: cell-toggle | when: cell is clicked | provides: toggle cell value]
3. Apply glyph-specific neighbor toggles based on:
   - **g1**: Toggle cell below (if within bounds) when clicked value is 0
   - **g2**: Toggle cell above (if within bounds) when clicked value is 0
   - **g3**: Toggle diagonally opposite bottom-right cell (if within bounds) when clicked value is 0
4. Apply all changes simultaneously using the original board state
5. Clip changes at board boundaries (no out-of-bounds modifications)

## Verification
Confirm that the clicked cell's value has been inverted (0 became 1 or 1 became 0) without affecting any other cells

## Constraints / Guardrails
- Only the clicked cell is modified through the shared toggle operation
- Neighbor toggles depend on glyph type, value state, and position
- Boundary conditions are respected (no wrap-around)
- Changes are applied simultaneously using original state

## Output
Board state with updated cell values according to glyph-specific rules and shared toggle operation
