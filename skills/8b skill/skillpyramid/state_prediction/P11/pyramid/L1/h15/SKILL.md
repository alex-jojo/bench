---
name: state-prediction-p11-h15
description: |
  Applies glyph-specific neighbor flips using a reusable toggle operation for the clicked cell
---

# Skill for Glyph-Specific Neighbor Flips

## Purpose
Applies glyph-specific neighbor flip rules using a reusable toggle operation for the clicked cell. This skill handles directional interactions based on glyph type while delegating the core toggle operation to a shared skill.

## When to Use
- When applying transition rules for glyphs g1, g2, or g3
- After identifying the clicked cell's glyph and original value

## Inputs / Expected Context
- The clicked cell's glyph (g1/g2/g3)
- The clicked cell's original value (0 or 1)
- The board state before any changes
- Reuse of [toggle-clicked-cell] for core toggle operation

## Workflow
1. Identify the glyph of the clicked cell (g1/g2/g3)
2. Check the original value of the clicked cell (0 or 1)
3. Apply glyph-specific rules:
   - [reuse skill: toggle-clicked-cell | when: clicked cell is 1 | provides: toggle clicked cell] if original value is 1
   - For **g1**: If original value is 1, flip the cell below it
   - For **g2**: If original value is 1, flip the cell left of it
   - For **g3**: If original value is 1, flip the cell right of it
4. Handle boundaries: Skip out-of-bounds neighbors
5. Update all cells simultaneously using the original board state

## Verification
- Confirm the clicked cell's value has been toggled
- Ensure neighbor flips match glyph-specific rules
- Validate boundary conditions are respected

## Constraints / Guardrails
- Must use original board state for all updates
- Neighbor flips are handled by glyph-specific rules
- Cannot modify cells outside the board boundaries

## Output
- Clicked cell's value toggled (0↔1)
- Specified neighbor flipped based on glyph rules
- All other cells remain unchanged
