---
name: state-prediction-p11-h13
description: |
  Skill: Glyph-specific transition rules with base toggle operation
---

# Skill: Glyph-specific transition rules with base toggle operation

## Purpose
Applies glyph-specific neighbor-flipping rules on top of the base toggle-clicked-cell operation for g1, g2, and g3 glyphs.

## When to Use
- When applying glyph-specific transition rules for g1, g2, or g3
- After executing the base toggle-clicked-cell operation

## Inputs / Expected Context
- The clicked cell's glyph (g1/g2/g3)
- The clicked cell's original value (0 or 1)
- The board state before any changes
- The toggle-clicked-cell skill as a prerequisite

## Workflow
1. Execute [reuse skill: toggle-clicked-cell | when: any value | provides: toggle the cell] to flip the clicked cell
2. Based on the original value of the clicked cell:
   - For g1: Flip the down neighbor if original value was 0
   - For g2: Flip the left neighbor if original value was 1
   - For g3: Flip the right neighbor if original value was 1
3. Apply all changes simultaneously using the original board state

## Verification
- Confirm the clicked cell's value has flipped
- Verify the specified neighbor was flipped based on original value
- Ensure no other cells were modified

## Constraints / Guardrails
- Must use the original board state for all updates
- Neighbor flips only occur for specified directions
- Boundary cells clip to board edges with no neighbor interactions

## Output
- Clicked cell value flipped (0↔1)
- Specified neighbor flipped based on original value
- All other cells remain unchanged
