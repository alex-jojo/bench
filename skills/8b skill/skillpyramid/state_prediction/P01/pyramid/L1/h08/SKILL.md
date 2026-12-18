---
name: state-prediction-p01-h08
description: |
  Skill for Board Transition Rules with base toggle operation
---

# Skill for Board Transition Rules with base toggle operation

## Purpose
Applies glyph-specific transition rules to a board state, using a reusable base toggle operation for all glyphs.

## When to Use
- When applying transition rules to a board with glyphs g1, g2, or g3
- After initializing the board state and identifying the clicked cell

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph type (g1, g2, or g3)
- The board state before any updates

## Workflow
1. **g1/g3**: [reuse skill: toggle-clicked-cell | when: clicked cell is g1 or g3 | provides: toggle clicked cell]
2. **g2**: 
   a. [reuse skill: toggle-clicked-cell | when: clicked cell is g2 | provides: toggle clicked cell]
   b. Toggle the right neighbor (if within bounds)
3. **Boundary Handling**: If the clicked cell is at the right edge, the right neighbor is ignored

## Verification
- Confirm the clicked cell's value has flipped
- Ensure no other cells have changed unless specified by glyph rules
- Validate boundary conditions for right neighbor toggles

## Constraints / Guardrails
- **No neighbor effects**: Base toggle operation only affects the clicked cell
- **Glyph specificity**: g3's neighbor rules are handled in separate skills
- **Boundary handling**: Cells at edges have no additional constraints

## Output
- The clicked cell's value is flipped (0↔1)
- Right neighbor toggled for g2 (if within bounds)
- All other cells remain unchanged
