---
name: state-prediction-p07-h16
description: |
  Skill Output
---

# State Prediction P07 H16

## Purpose  
Applies consistent cell-flip rules for glyphs g1, g2, and g3, leveraging a shared base operation for toggling.

## When to Use  
When a cell with glyph g1, g2, or g3 is clicked, and the cell's state needs to be toggled.

## Inputs / Expected Context  
- Clicked cell's glyph (g1/g2/g3).  
- Clicked cell's original value (0 or 1).  

## Workflow  
1. Identify the glyph of the clicked cell.  
2. Check the cell's value before the click (0 or 1).  
3. [reuse skill: base-cell-flip | when: any glyph clicked | provides: cell flip]  
4. No changes to neighboring cells are applied.  

## Verification  
Confirm the clicked cell's state flips (0 ↔ 1) and no neighbors are modified.  

## Constraints / Guardrails  
- Applies to all glyphs (g1/g2/g3).  
- No neighbor interactions.  
- Boundary checks: Clip at board edges, but neighbors are unaffected.  

## Output  
Clicked cell's value flipped (0 ↔ 1), with no changes to neighbors.
