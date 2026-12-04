---
name: state-prediction-p07-h12
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3 (with reuse)
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose
Define how clicking cells with glyphs g1, g2, and g3 affects their values and neighbors, reusing a shared self-toggle capability.

## When to Use
When applying glyph-specific rules for state transitions on a 3x3 grid with predefined glyphs.

## Inputs / Expected Context
- Current board state (values of cells A-I)
- Clicked cell's glyph and value (0 or 1)
- Confirmation that neighbor cells should remain unchanged for g1/g2

## Workflow
1. **For g1 cells**:
   - [reuse skill: cell-self-toggle | when: g1 cell clicked | provides: toggle cell value 0↔1]
   - Apply the self-toggle operation (handled by `cell-self-toggle`) regardless of initial state.

2. **For g2 cells**:
   - [reuse skill: cell-self-toggle | when: g2 cell clicked | provides: toggle cell value 0↔1]
   - Apply the self-toggle operation (handled by `cell-self-toggle`) regardless of initial state.

3. **For g3 cells**:
   - If the clicked cell is **0**, toggle itself and the cell to the left (if it exists).
   - If the cell is **1**, do nothing.
   - Apply changes simultaneously using the original board state.

## Verification
- For g1/g2: Confirm only the clicked cell toggles (0↔1), no neighbor changes.
- For g3: Confirm self and left-cell toggles (if applicable), no other changes.

## Constraints / Guardrails
- g1/g2 rules now delegate to `cell-self-toggle` for toggling.
- g3 behavior remains unchanged (left-toggle only when value is 0).
- Original board state is used for simultaneous updates.

## Output
- Updated board state reflecting toggles per glyph rules, with g1/g2 using `cell-self-toggle` for self-only toggles.
