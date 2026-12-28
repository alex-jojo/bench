---
name: state-prediction-p07-h13
description: |
  Button Click Transition Rules for Glyphs g1, g2, and g3
---

# Skill: Button Click Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Implement consistent state-flipping behavior for cells with glyphs g1, g2, and g3, leveraging a reusable base operation.

## When to Use  
When a cell with glyph g1, g2, or g3 is clicked, and the cell's state needs to be toggled (0 ↔ 1) without modifying neighbors.

## Inputs / Expected Context  
- Clicked cell's glyph (g1/g2/g3).  
- Clicked cell's original value (0 or 1).  
- Original board state for neighbor calculations.

## Workflow  
1. Identify the clicked cell's glyph.  
2. Check its current state (0 or 1).  
3. [reuse skill: base-cell-flip | when: any glyph clicked | provides: cell state flip with no neighbor changes]

## Verification  
Confirm the clicked cell's state flips (0 ↔ 1) and no neighbors are modified. Verify that neighbor values remain unchanged as per the original board state.

## Constraints / Guardrails  
- Applies to all glyphs (g1/g2/g3).  
- No neighbor interactions.  
- Boundary checks: Clip at board edges, but neighbors are unaffected.  
- Assumes no glyph-specific neighbor effects beyond base toggling.

## Output  
Clicked cell's value flipped (0 ↔ 1), with no changes to neighbors.
