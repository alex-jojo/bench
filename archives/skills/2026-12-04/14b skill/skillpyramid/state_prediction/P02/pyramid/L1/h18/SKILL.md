---
name: state-prediction-p02-h18
description: |
  Provisional Skill for Instance P02 (Delegates to Shared Glyph Toggle Logic)
---

# Provisional Skill for Instance P02

## Purpose
Apply glyph-specific state transitions for instance P02 using the shared glyph-state-conditional-toggle capability to handle toggling and neighbor effects.

## When to Use
When executing state transitions for instance P02's board, with glyph-specific rules for g1, g2, and g3 cells.

## Inputs / Expected Context
- Current board state (array of 0/1 values)
- Clicked cell's position (row, column)
- Glyph type of the clicked cell
- Original value of the clicked cell (0 or 1)

## Workflow
1. **For g1:**  
   - Use [reuse skill: glyph-state-conditional-toggle | when: applying glyph-specific rules with neighbor effects | provides: conditional neighbor toggles based on pre-click value] to toggle the cell and apply neighbor effects (cell below if original value was 1).

2. **For g3:**  
   - Use [reuse skill: glyph-state-conditional-toggle | when: applying glyph-specific rules with neighbor effects | provides: conditional neighbor toggles based on pre-click value] to toggle the cell and apply neighbor effects (cell to the right if original value was 1).

3. **For g2:**  
   - Use [reuse skill: glyph-state-conditional-toggle | when: applying glyph-specific rules with neighbor effects | provides: conditional neighbor toggles based on pre-click value] to toggle the cell (no neighbor effects regardless of value).

## Verification
- Confirm that the shared glyph-state-conditional-toggle skill is applied correctly for each glyph type.
- Ensure boundary clipping and simultaneous updates are preserved as per the shared skill's constraints.

## Constraints / Guardrails
- Only applies to single-click operations.
- Does not handle multi-step interactions or chained effects.
- Relies on the shared skill's rules for neighbor effects and value toggling.

## Output
Modified board state with:
- Clicked cell toggled based on original value and glyph rules.
- Potential neighbor toggles applied based on original value and glyph-specific rules.
- All changes applied simultaneously using the original board state.
