---
name: base-cell-flip
description: |
  Base rule for toggling clicked cells regardless of glyph type.
---

# Base Cell Flip  

## Purpose  
Flips the clicked cell's state (0 ↔ 1) without affecting neighbors.  

## When to Use  
Any glyph (g1/g2/g3) is clicked, and the cell's state needs to be toggled.  

## Inputs / Expected Context  
- Clicked cell's glyph (g1/g2/g3).  
- Clicked cell's original value (0 or 1).  

## Workflow  
[reuse skill: base-cell-flip | when: any glyph clicked | provides: cell state toggling]  
1. Identify the clicked cell's glyph.  
2. Toggle the cell's value (0 → 1 or 1 → 0).  
3. Leave all neighbors unchanged.  

## Verification  
Confirm the clicked cell's state flips (0 ↔ 1) and no neighbors are modified.  

## Constraints / Guardrails  
- Applies to all glyphs (g1/g2/g3).  
- No neighbor interactions.  
- Boundary checks: Clip at board edges, but neighbors are unaffected.  

## Output  
Clicked cell's value flipped (0 ↔ 1), with no changes to neighbors.
