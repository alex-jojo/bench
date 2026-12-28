---
name: state-prediction-p11-h18
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3 (delegates to base-cell-flip)
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Apply universal cell-flip rules for glyphs g1, g2, and g3, delegating to a base atomic capability.

## When to Use  
When a cell with glyph g1, g2, or g3 is clicked, and no neighbor-based rules are applicable.

## Inputs / Expected Context  
- A cell with any glyph (g1, g2, g3).  
- The cell's current value (0 or 1).  

## Workflow  
1. Identify the clicked cell's glyph.  
2. Check its original value (0 or 1).  
3. [reuse skill: base-cell-flip | when: glyph is clicked | provides: flip the clicked cell's value]  
4. No neighbors are modified unless the rule explicitly affects them (not observed in this case).  

## Verification  
Confirm the clicked cell's value has toggled (0 ↔ 1) and no neighbors have been modified.  

## Constraints / Guardrails  
- No neighbor cells are affected by the flip.  
- Applies to all glyphs (g1, g2, g3) uniformly.  
- Boundary cells (edges of the board) are treated as having no neighbors.  

## Output  
The clicked cell's value is flipped (0 ↔ 1), with no changes to adjacent cells.
