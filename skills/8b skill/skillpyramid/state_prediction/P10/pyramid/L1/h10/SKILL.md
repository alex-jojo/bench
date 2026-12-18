---
name: state-prediction-p10-h10
description: |
  Skill for P10: Button Click Transition Rules with Toggle Reuse
---

# Skill for P10: Button Click Transition Rules

## Purpose
Applies glyph-specific click rules using a shared toggle operation for the clicked cell.

## When to Use
- When handling button clicks in the P10 grid task
- For glyph-specific transition logic (g1/g2/g3)

## Inputs / Expected Context
- The clicked cell's glyph (g1/g2/g3)
- The clicked cell's current value (0 or 1)
- The board state before the click

## Workflow
1. **Identify the glyph** of the clicked cell.
2. [reuse skill: toggle-clicked-cell | when: cell is clicked | provides: toggle value]
3. **Apply glyph-specific neighbor rules** based on the original board state.
4. **Leave all other cells unchanged** (no neighbor interactions).

## Verification
- Confirm the clicked cell's value has been inverted
- Ensure no neighboring cells have been modified
- Validate glyph-specific neighbor rule applications

## Constraints / Guardrails
- No neighbor interactions are allowed outside of glyph-specific rules
- Applies to all glyphs (g1/g2/g3) uniformly
- Boundary cells are handled by ignoring non-existent neighbors
- Glyph-specific rules must use the original board state

## Output
The updated board state with the clicked cell's value toggled and glyph-specific neighbor rules applied
