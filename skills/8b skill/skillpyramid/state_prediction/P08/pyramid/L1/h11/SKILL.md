---
name: state-prediction-p08-h11
description: |
  Skill for Transition Rules of Glyphs g1, g2, g3 using base toggle operation
---

# Skill for Transition Rules of Glyphs g1, g2, g3

## Purpose
Apply glyph-specific transition rules using the base cell toggle operation for g1, g2, and g3 glyphs.

## When to Use
- When handling transition rules for glyphs g1, g2, or g3
- As a specialized implementation of the base toggle operation

## Inputs / Expected Context
- The cell's current value (0 or 1) before the click
- The cell's position on the 3x3 grid
- The glyph type (g1, g2, or g3) for specialized behavior

## Workflow
1. [reuse skill: toggle-cell-value | when: cell clicked | provides: value inversion]
2. For glyph-specific behavior:
   - g1: Toggle cell value (no neighbor interaction)
   - g2: Toggle cell value (no neighbor interaction)
   - g3: Toggle cell value (no neighbor interaction)
3. Maintain original board state for all other cells

## Verification
- Confirm the clicked cell's value has flipped
- Ensure no other cells were modified
- Validate glyph-specific behavior matches documented patterns

## Constraints / Guardrails
- Does not affect neighboring cells (per observed trajectory data)
- Clips at board boundaries (no action taken for out-of-bounds cells)
- Does not trigger chained clicks
- Maintains original board state for all cells except the clicked one

## Output
The clicked cell's value is inverted (0 ↔ 1) according to its glyph's rules
