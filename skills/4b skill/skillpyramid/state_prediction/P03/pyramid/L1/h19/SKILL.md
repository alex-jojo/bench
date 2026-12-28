---
name: state-prediction-p03-h19
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3 with base flipping delegated
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose
Apply state transitions for glyphs g1, g2, and g3, delegating base flipping to a reusable operation.

## When to Use
- When resolving state transitions for glyph-based clicks.
- As a composite skill integrating base flipping with neighbor rules.

## Inputs / Expected Context
- Clicked cell's glyph (g1, g2, or g3).
- Clicked cell's original value (0 or 1).
- Board state for neighbor interactions.

## Workflow
1. Identify the glyph of the clicked cell.
2. Check its original value (before the click).
3. Apply the rule for the glyph and its value:
   - **g1 (1):** [reuse skill: cell-value-flip | when: clicked is 1 | provides: flip cell] and flip the cell to the right.
   - **g2 (0):** [reuse skill: cell-value-flip | when: clicked is 0 | provides: flip cell].
   - **g3 (1):** [reuse skill: cell-value-flip | when: clicked is 1 | provides: flip cell].
4. Clip at boundaries and apply changes simultaneously using the original board state.

## Verification
- Confirm the clicked cell's value is flipped (0 ↔ 1) via the reused operation.
- Validate neighbor interactions match the original rule for the glyph.
- Ensure no unintended changes to uninvolved cells.

## Constraints / Guardrails
- Applies to all glyphs (g1, g2, g3) uniformly for base flipping.
- Delegates cell flipping to "cell-value-flip" for consistency.
- Preserves neighbor interaction logic from original rules.
- Assumes the clicked cell is within board bounds.

## Output
State transitions applied according to glyph-specific rules, with base flipping handled via reusable operation.
