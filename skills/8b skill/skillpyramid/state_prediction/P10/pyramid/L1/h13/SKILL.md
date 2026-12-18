---
name: state-prediction-p10-h13
description: |
  Skill for Puzzle Instance P10 with reused toggle operation
---

# Skill for Puzzle Instance P10

## Purpose
Applies glyph-specific transition rules to a 3x3 board using a reusable toggle operation.

## When to Use
- When solving Puzzle Instance P10 with state prediction
- When applying glyph-specific transition rules with a shared toggle mechanism

## Inputs / Expected Context
- The clicked cell's glyph (g1/g2/g3)
- The clicked cell's current value (0 or 1)
- The board state before the click

## Workflow
1. **Identify Glyph**: Determine the glyph of the clicked button (e.g., g1, g2, g3).
2. **Check State**: Note the original state (0 or 1) of the clicked cell.
3. [reuse skill: toggle-clicked-cell | when: cell click | provides: toggle value]
4. **Boundary Handling**: If the clicked cell is at the edge, ensure neighbors are clipped to the board boundaries.
5. **No Neighbor Effects**: Based on observed steps, no neighbor changes are triggered for any glyph.

## Verification
- Confirm the clicked cell's value has been inverted
- Ensure no neighboring cells have been modified
- Validate glyph-specific rules are applied correctly

## Constraints / Guardrails
- No neighbor interactions are allowed
- Applies to all glyphs (g1/g2/g3) uniformly
- Boundary cells are handled by ignoring non-existent neighbors

## Output
The updated board state with the clicked cell's value toggled according to glyph-specific rules
