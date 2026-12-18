---
name: state-prediction-p08-h04
description: |
  Skill for Transition Rules of Glyphs g1, g2, g3 with shared toggle operation
---

# Skill for Transition Rules of Glyphs g1, g2, g3

## Purpose
Applies glyph-specific transition rules using a shared toggle operation for cell value flipping, with additional neighbor effects for g3.

## When to Use
- When handling transition rules for glyphs g1, g2, or g3
- As a specialized skill for glyph-specific behavior after applying the base toggle operation

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph (g1, g2, or g3)
- The board state before the click
- The toggle-cell-value skill for base value flipping

## Workflow
1. Identify the clicked cell's glyph and value
2. [reuse skill: toggle-cell-value | when: value matches glyph rule | provides: base value flip]
3. For g3:
   - If original value was 1, toggle the right neighbor using the original board state
4. Apply all changes simultaneously using the original board state

## Verification
- Confirm the clicked cell's value has changed according to glyph rules
- Ensure neighboring cells are modified only as specified by the glyph's rules

## Constraints / Guardrails
- Only affects the clicked cell and its neighbors as defined by glyph rules
- Applies regardless of glyph type
- Respects board boundaries (no changes for out-of-bound neighbors)
- Requires the toggle-cell-value skill to be available for base operations

## Output
- The updated board state with glyph-specific changes applied
