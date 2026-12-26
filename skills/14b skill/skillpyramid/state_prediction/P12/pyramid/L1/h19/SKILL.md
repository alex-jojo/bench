---
name: state-prediction-p12-h19
description: |
  Skill for Instance P12 with reusable cell-value-flip operation
---

# State Prediction for Instance P12

## Purpose
Predict board state changes for Instance P12 using glyph-specific neighbor rules while reusing the universal cell-value-flip operation.

## When to Use
When executing step H19 for Instance P12, after identifying the clicked cell's glyph and pre-click state.

## Inputs / Expected Context
- The clicked cell's glyph (g1/g2/g3)
- The clicked cell's pre-click value (0 or 1)
- Original board state for boundary clipping and simultaneous updates

## Workflow
1. Identify the glyph of the clicked cell
2. Check the clicked cell's value (0 or 1) before the click
3. Use [reuse skill: cell-value-flip | when: any click | provides: toggled cell value] to flip the clicked cell's value
4. Apply glyph-specific neighbor rules based on the original pre-click state:
   - **g1**: If the clicked cell was 1, flip the cell directly below (if within bounds)
   - **g2**: If the clicked cell was 1, flip the cell to the left (if exists). If the clicked cell was 0, flip all existing neighbors above and to the left (if exist)
   - **g3**: If the clicked cell was 1, no additional neighbors are flipped
5. Clip changes at board boundaries (no flips for out-of-bounds cells)
6. Apply all changes simultaneously using the original board state

## Verification
Confirm:
- The clicked cell's value was toggled via cell-value-flip
- Glyph-specific neighbor rules were applied correctly based on original state
- Boundary clipping was enforced for all neighbor operations

## Constraints / Guardrails
- Neighbor flips depend only on original pre-click state
- No chained reactions or recursive clicks
- Always use original board state for simultaneous updates
- g3 behavior for 0-value clicks remains unverified
- g2 left-neighbor rules may vary by position

## Output
Updated board state reflecting toggled cell value and glyph-specific neighbor changes
