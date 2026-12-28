---
name: state-prediction-p03-h06
description: |
  Skill Output
---

# Skill Output

## Purpose
Applies glyph-specific state transitions by delegating to a shared cell-value-flip operation and applying neighbor rules based on the glyph and original state.

## When to Use
- When handling state transitions for cells with glyphs g1, g2, or g3.
- When a cell is clicked and its value needs to be flipped with neighbor updates based on the glyph and original state.

## Inputs / Expected Context
- The clicked cell's current value (0 or 1).
- The cell's glyph (g1, g2, or g3) for determining neighbor rules.
- The original board state for neighbor calculations.

## Workflow
1. Check the clicked cell's original value and glyph.
2. [reuse skill: cell-value-flip | when: clicked on 0/1 | provides: flip clicked cell] to toggle the cell's value.
3. Apply neighbor updates based on the glyph and original state using the neighbor_table:
   - For g1: (0,0) → 1, (0,1) → 1
   - For g2: (1,1) → 0, (1,0) → 1
   - For g3: (1,0) → 0, (1,1) → 1
4. Ensure updates are applied simultaneously using the original board state.

## Verification
- Confirm the clicked cell's value has flipped (0 ↔ 1).
- Validate neighbor updates follow the neighbor_table based on original clicked and neighbor values.
- Ensure no unintended changes to cells outside the defined stencil.

## Constraints / Guardrails
- [reuse skill: cell-value-flip | when: clicked on 0/1 | provides: flip clicked cell] applies uniformly to all glyphs.
- Neighbor updates are based on original values, not modified ones.
- Assumes the clicked cell is within board bounds and has valid neighbors.
- Uncertain rules for g1 and g2 when clicked on 0 require further observations.

## Output
The clicked cell's value is flipped (0 ↔ 1) with neighbor updates applied according to the glyph and original state.
