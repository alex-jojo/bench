---
name: state-prediction-p03-h20
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, g3 with cell value flip reuse
---

# State-Transition Rules for Glyphs g1, g2, g3

## Purpose
Implement state transitions for glyphs g1, g2, and g3, delegating core cell-flip operations to a reusable skill.

## When to Use
- When applying glyph-specific state transitions to a 3x3 board.
- As a foundation for higher-level board-state prediction skills.

## Inputs / Expected Context
- The clicked cell's original value (0 or 1).
- The cell's glyph (g1, g2, or g3) for identification.
- The board's current state (for neighbor calculations).

## Workflow
1. [reuse skill: cell-value-flip | when: cell clicked | provides: value flip]
2. For g1:
   - If clicked is 0: flip left and right neighbors.
   - If clicked is 1: set left/right neighbors to 0/1 based on original state.
3. For g2:
   - If clicked is 0: flip up and down neighbors.
   - If clicked is 1: set up/down neighbors to 0/1 based on original state.
4. For g3:
   - Flip the clicked cell.
   - Leave up and right neighbors unchanged.

## Verification
- Confirm the clicked cell's value has flipped (0 ↔ 1).
- Verify neighbor changes match glyph-specific rules.
- Ensure no unintended modifications to non-adjacent cells.

## Constraints / Guardrails
- Applies only to valid board cells (1-9).
- Neighbors are calculated using original board state.
- Assumes glyph-specific neighbor patterns are correctly defined.

## Output
- Clicked cell value flipped (0 ↔ 1).
- Neighbor cells modified according to glyph-specific rules.
- No chained clicks or boundary violations.
