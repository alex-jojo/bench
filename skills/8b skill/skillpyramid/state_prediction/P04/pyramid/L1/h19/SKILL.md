---
name: state-prediction-p04-h19
description: |
  Skill for P04: Transition Rules for Glyphs g1, g2, g3 with shared cell flip operation
---

# Skill for P04: Transition Rules for Glyphs g1, g2, g3

## Purpose
Apply glyph-specific transition rules for g1, g2, and g3, using a shared cell flip operation.

## When to Use
When handling transitions for glyphs g1, g2, or g3 in the P04 task, where the clicked cell's value must be flipped and neighbors may be affected based on glyph type.

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's position on the board
- The glyph type (g1, g2, or g3)

## Workflow
1. **Check the clicked cell's original value** (before the click).  
2. **Apply the glyph-specific rule** based on the value:  
   - For **g1**: If value is **1**, [reuse skill: flip-cell-value | when: cell value is 1 | provides: flip cell]. No neighbor flips.  
   - For **g2**: If value is **1**, [reuse skill: flip-cell-value | when: cell value is 1 | provides: flip cell] and flip the right neighbor.  
   - For **g3**: If value is **0**, [reuse skill: flip-cell-value | when: cell value is 0 | provides: flip cell] and flip the left neighbor.  
3. **Clamp changes to board boundaries** (no wrap-around).  
4. **Apply all changes simultaneously** using the original board state.  

## Verification
Confirm the clicked cell's value is flipped and neighbors are updated as per glyph-specific rules. Ensure no unintended side effects from neighbor flips.

## Constraints / Guardrails
- Only affects the clicked cell and specified neighbors
- Applies to all glyph types (g1, g2, g3)
- Neighbor flips are determined by the original value before the click

## Output
The clicked cell's value is toggled (0→1 or 1→0), and neighbors are updated according to glyph-specific rules.
