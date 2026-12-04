---
name: state-prediction-p08-h11
description: |
  Skill for Instance P08 with reused toggle operation
---

# State Prediction for Instance P08

## Purpose
Predict cell state changes for Instance P08 based on glyph-specific rules and the shared toggle operation

## When to Use
When executing click operations on Instance P08's 3x3 grid with glyph-specific behavior patterns

## Inputs / Expected Context
- Current board state (cells A-I with 0/1 values)
- Clicked cell identifier (A-I)
- Glyph type of the clicked cell (g1/g2/g3)

## Workflow
1. [reuse skill: toggle-cell-value | when: any cell click | provides: base value inversion]
2. For g1 cells:
   - Apply the base toggle operation (already handled by reuse reference)
   - No additional neighbor effects
3. For g2 cells:
   - Apply the base toggle operation (already handled by reuse reference)
   - No additional neighbor effects
4. For g3 cells:
   - Apply the base toggle operation (already handled by reuse reference)
   - If original value was 0, additionally toggle the cell to the right (if within board boundaries)
5. Apply all changes simultaneously using original board state
6. Clip at board boundaries and maintain unchanged cells

## Verification
- Confirm base cell toggle matches expected inversion (0↔1) via [reuse skill: toggle-cell-value]
- For g3 cells, verify right-neighbor toggle when original value was 0
- Ensure all changes are applied simultaneously without chained effects

## Constraints / Guardrails
- Only affects clicked cell and potentially one neighbor (for g3)
- Does not trigger additional clicks or chained operations
- Operates on original board state before any changes
- Neighbor toggles only occur when original value was 0

## Output
Board state with updated cell values based on glyph-specific rules and the shared toggle operation
