---
name: state-prediction-p11-h02
description: |
  Applies glyph-specific toggle rules by reusing the core toggle-clicked-cell operation
---

# Skill for Glyph Transition Rules

## Purpose
Applies glyph-specific toggle rules by reusing the core "toggle-clicked-cell" operation for all glyphs.

## When to Use
- When a cell with glyph `g1`, `g2`, or `g3` is clicked
- As a layered rule on top of the base toggle operation

## Inputs / Expected Context
- The clicked cell's glyph (g1/g2/g3)
- The clicked cell's original value (0 or 1)
- The board state before any changes

## Workflow
1. Identify the clicked cell's original value (0 or 1)
2. Check the glyph type (g1, g2, or g3)
3. Apply glyph-specific conditions:
   - [reuse skill: toggle-clicked-cell | when: value is 1 and glyph is g1 | provides: toggle]
   - [reuse skill: toggle-clicked-cell | when: any value and glyph is g2 | provides: toggle]
   - [reuse skill: toggle-clicked-cell | when: value is 0 and glyph is g3 | provides: toggle]
4. Leave all neighboring cells unchanged
5. Apply changes simultaneously using the original board state

## Verification
- Confirm the clicked cell's value has flipped according to glyph rules
- Ensure no neighboring cells have been modified
- Verify conditions match the glyph-specific toggle logic

## Constraints / Guardrails
- No neighbor interactions are allowed
- Must use the original board state for all updates
- Glyph-specific conditions override the base toggle operation

## Output
- The clicked cell's value is flipped according to its glyph's rule
- All other cells remain unchanged
