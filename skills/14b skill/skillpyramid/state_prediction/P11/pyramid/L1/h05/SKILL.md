---
name: state-prediction-p11-h05
description: |
  Skill for Instance P11 with shared cell toggle
---

# State Prediction for Instance P11

## Purpose
Predict cell state changes for Instance P11 using glyph-specific rules with a shared atomic toggle operation.

## When to Use
When interacting with Instance P11's board and applying glyph-specific toggle rules that require self-value inversion.

## Inputs / Expected Context
- A 3x3 board with cells labeled 0 or 1 (A-I)
- Clicked cell identified by its position (A-I)
- Original board state before any clicks

## Workflow
### Glyph g1
1. Click a g1 cell with original value 0.
2. [reuse skill: cell-toggle-self | when: clicked cell is 0 | provides: toggle self]
3. If the down neighbor exists, flip it (0→1).

### Glyph g2
1. Click a g2 cell with original value 1.
2. [reuse skill: cell-toggle-self | when: clicked cell is 1 | provides: toggle self]
3. If the down-right neighbor exists, flip it (0→1).

### Glyph g3
1. Click a g3 cell with original value 0.
2. [reuse skill: cell-toggle-self | when: clicked cell is 0 | provides: toggle self]
3. Clicking a g3 cell with original value 1 has no effect.

## Verification
- Confirm the clicked cell's value was toggled via cell-toggle-self.
- Verify neighbor changes match glyph-specific rules.
- Ensure no unintended cell modifications occurred.

## Constraints / Guardrails
- Always use original board state for simultaneous updates.
- Neighbor flips are clipped at board boundaries.
- Do not trigger chained clicks or modify non-target cells.

## Output
Board state with:
- Clicked cell value toggled (via cell-toggle-self)
- Specific neighbor cells modified per glyph rules
- All other cells unchanged
