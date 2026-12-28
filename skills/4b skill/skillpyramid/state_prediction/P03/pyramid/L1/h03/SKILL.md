---
name: state-prediction-p03-h03
description: |
  State transition rules for glyphs g1, g2, and g3 with cell value flip operation
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Define the effects of clicking cells with glyphs g1, g2, and g3, using a reusable cell value flip operation.

## When to Use  
- When applying transition rules for glyphs g1, g2, and g3.  
- As a base operation for state prediction in the given instance.

## Inputs / Expected Context  
- The clicked cell's current value (0 or 1).  
- The cell's glyph (g1, g2, or g3) for identification.  
- The original board state before the click.

## Workflow  
1. Identify the glyph of the clicked cell.  
2. Check the clicked cell's original value (0 or 1).  
3. [reuse skill: cell-value-flip | when: cell clicked | provides: flip clicked cell's value (0 ↔ 1)]  
4. No neighbors are modified.  

## Verification  
- Confirm the cell's value has flipped (0 ↔ 1) after the operation.  
- Ensure no unintended changes to neighboring cells.  

## Constraints / Guardrails  
- Applies to all glyphs (g1, g2, g3) uniformly.  
- Does not handle neighbor interactions or boundary conditions.  
- Assumes the clicked cell is within board bounds.  

## Output  
The clicked cell's value is flipped (0 ↔ 1), with no changes to neighboring cells.
