---
name: state-prediction-p12-h11
description: |
  Skill for Instance P12 with reused cell-flip operation
---

# State Prediction for Instance P12

## Purpose
Predict the board state changes for Instance P12 by applying glyph-specific neighbor rules after flipping the clicked cell using a shared atomic operation.

## When to Use
When executing specific trajectories (e.g., H11 steps) for Instance P12, after clicking a cell with a particular glyph.

## Inputs / Expected Context
- Current board state (cell values and glyphs)
- Clicked cell identifier (A-I)
- Pre-click value of the clicked cell (0 or 1)

## Workflow
1. [reuse skill: cell-value-flip | when: any cell click | provides: flipped cell value]
2. For **Glyph g1**:
   - If pre-click value was **1**, also flip the cell directly below (down)
   - If pre-click value was **0**, no additional flips
3. For **Glyph g2**:
   - If pre-click value was **1**, also flip the cell directly above (up) if it exists
   - If pre-click value was **0**, no additional flips
4. For **Glyph g3**:
   - No additional flips beyond the cell-value-flip operation

## Verification
Confirm:
- The clicked cell's value was toggled via cell-value-flip
- Any additional neighbor flips (if applicable) match the glyph-specific rules
- Boundary checks prevent out-of-bounds operations

## Constraints / Guardrails
- Neighbor flips only occur when pre-click value was 1
- Only the original board state is used for simultaneous updates
- No chained reactions beyond the defined neighbor rules

## Output
Updated board state with cell flips applied according to glyph-specific rules
