---
name: state-prediction-p12-h01
description: |
  Skill for Instance P12 with reused cell-flip operation
---

# State Prediction for Instance P12

## Purpose
Predict and apply glyph-specific neighbor effects after reusing the universal cell-flip operation.

## When to Use
When executing actions on Instance P12's 3x3 grid, after delegating the base cell-flip to the atomic operation.

## Inputs / Expected Context
- Current board state (A-I values)
- Clicked cell's glyph (g1/g2/g3)
- Clicked cell's pre-click value (0 or 1)

## Workflow
1. [reuse skill: cell-value-flip | when: click | provides: toggle clicked cell]
2. For g1: After flipping clicked cell, also flip right neighbor (if in bounds)
3. For g2: No additional neighbor effects required
4. For g3: No additional neighbor effects required
5. Apply all changes simultaneously using original board state

## Verification
1. Confirm clicked cell value was toggled via cell-value-flip
2. Verify neighbor flips match glyph-specific rules:
   - g1: Right neighbor flipped (if in bounds)
   - g2/g3: No neighbor changes

## Constraints / Guardrails
- Neighbor effects only apply after base cell flip
- Boundary clipping applies to neighbor operations
- No chained reactions beyond initial flip

## Output
Board state with updated cell values per glyph-specific rules
