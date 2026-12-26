---
name: state-prediction-p08-h04
description: |
  Skill for Transition Rules of Glyphs g1, g2, g3 using base toggle operation
---

# Skill for Transition Rules of Glyphs g1, g2, g3

## Purpose
Apply glyph-specific transition rules using the base cell toggle operation for the 3x3 grid.

## When to Use
- When handling transition rules for glyphs g1, g2, or g3
- As a specialized skill for glyph-based interaction patterns

## Inputs / Expected Context
- The cell's current value (0 or 1) before the click
- The cell's position on the 3x3 grid
- The glyph type (g1, g2, or g3) of the clicked cell

## Workflow
1. [reuse skill: toggle-cell-value | when: cell clicked | provides: base toggle operation]
2. For glyph-specific behavior:
   - **g1:** Only toggle the clicked cell (no neighbors)
   - **g2:** Only toggle the clicked cell (no neighbors)
   - **g3:** Toggle the clicked cell and adjacent cells (up/down/left/right)
3. Simultaneously update all affected cells using the original board state

## Verification
- Confirm the clicked cell's value has flipped
- Ensure adjacent cells are toggled for g3
- Validate no unintended side effects from boundary conditions

## Constraints / Guardrails
- Clips at board boundaries (no action taken for out-of-bounds cells)
- Does not trigger chained clicks
- Maintains original glyph-specific neighbor interaction rules

## Output
The clicked cell and its neighbors (if applicable) have their values inverted (0 ↔ 1) according to the glyph's transition rule
