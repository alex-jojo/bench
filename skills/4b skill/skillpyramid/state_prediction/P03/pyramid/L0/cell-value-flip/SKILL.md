---
name: cell-value-flip
description: |
  Flip the clicked cell's value (0 ↔ 1) independently of its glyph or neighbors
---

# Cell Value Flip  

## Purpose  
Flip the value of a clicked cell between 0 and 1 without considering glyph type or neighbor interactions.  

## When to Use  
- When a cell is clicked and its value needs to be toggled.  
- As a base operation for higher-level skills that handle neighbor effects.  
- [reuse skill: cell-value-flip | when: cell clicked | provides: value flip]

## Inputs / Expected Context  
- The clicked cell's current value (0 or 1).  
- The cell's glyph (g1, g2, or g3) for identification.  

## Workflow  
1. Check the clicked cell's original value.  
2. Flip the value: 0 → 1 or 1 → 0.  
3. Update only the clicked cell; no neighbors are modified.  

## Verification  
- Confirm the cell's value has flipped (0 ↔ 1) after the operation.  
- Ensure no unintended changes to neighboring cells.  

## Constraints / Guardrails  
- Applies to all glyphs (g1, g2, g3) uniformly.  
- Does not handle neighbor interactions or boundary conditions.  
- Assumes the clicked cell is within board bounds.  

## Output  
The clicked cell's value is flipped (0 ↔ 1), with no changes to neighboring cells.
