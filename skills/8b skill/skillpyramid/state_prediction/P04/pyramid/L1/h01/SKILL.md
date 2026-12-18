---
name: state-prediction-p04-h01
description: |
  Skill for P04: State-Transition Rules for Glyphs g1, g2, and g3 with flipped cell reuse
---

# Skill for P04: State-Transition Rules for Glyphs g1, g2, and g3

## Purpose
Apply state-transition rules for glyphs g1, g2, and g3, using a reusable flip operation for clicked cells.

## When to Use
When handling state transitions for glyphs g1, g2, or g3 in the P04 instance, with a focus on flipping clicked cells.

## Inputs / Expected Context
- The clicked cell's glyph (g1, g2, or g3)
- The clicked cell's original value (0 or 1)
- The board state before any changes

## Workflow
1. Identify the glyph of the clicked cell (g1, g2, or g3).
2. [reuse skill: flip-cell-value | when: cell is clicked | provides: toggled value]  
   - Toggle the clicked cell's value (0→1 or 1→0) using the reusable flip operation.
3. If the glyph is g3:  
   - Check the original value of the clicked cell (before flipping).  
   - If the original value was 1, flip the left neighbor's value (if it exists).  
   - If the original value was 0, leave neighbors unchanged.  
4. Apply all changes simultaneously using the original board state.

## Verification
- Confirm the clicked cell's value is toggled.  
- For g3, verify the left neighbor's value is flipped only if the original clicked value was 1.  
- Ensure no other cells are affected beyond the specified rules.

## Constraints / Guardrails
- Only affects the clicked cell and its left neighbor (for g3).  
- Applies to all glyph types (g1, g2, g3).  
- Requires the original value of the clicked cell for g3 neighbor logic.  
- Does not modify cells outside the specified rules.

## Output
- The clicked cell's value is toggled.  
- For g3, the left neighbor's value is flipped if the original clicked value was 1.  
- All changes are applied simultaneously using the original board state.
