---
name: state-prediction-p12-h13
description: |
  Skill for Instance P12 with reused cell-flipping operation
---

# Skill for Instance P12

## Purpose
Predict board state changes for Instance P12 using glyph-specific rules after toggling the clicked cell's value.

## When to Use
When executing a click sequence on Instance P12's 3x3 grid with glyphs g1, g2, g3.

## Inputs / Expected Context
- Current board state with cell values (0/1) and glyph assignments
- Click sequence specifying which cells are clicked in order

## Workflow
1. [reuse skill: cell-value-flip | when: any click | provides: toggle clicked cell's value]
2. Apply glyph-specific neighbor rules based on original board state:
   - **g1**: If original clicked value was **0**, flip down neighbor (if within bounds)
   - **g3**: No neighbor changes required
   - **g2**: Rules unresolved (no observations in this trajectory)

## Verification
Confirm that:
- Clicked cell's value is toggled (0↔1)
- g1's conditional down-neighbor flip occurs only when original value was 0
- g3 cells only toggle themselves
- g2 cells have no observed effect in this data

## Constraints / Guardrails
- Only apply rules using original board state before any clicks
- Clip at board boundaries for neighbor operations
- No chained reactions or recursive clicks
- g2 rules remain unresolved due to no observed clicks in this trajectory

## Output
Final board state after applying all clicks and glyph-specific rules
