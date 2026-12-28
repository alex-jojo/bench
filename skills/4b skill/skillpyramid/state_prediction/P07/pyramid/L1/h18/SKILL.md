---
name: state-prediction-p07-h18
description: |
  Skill: Transition Rules for Glyphs g1, g2, and g3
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
1. Identify the clicked cell's glyph.  
2. [reuse skill: base-cell-flip | when: any glyph | provides: cell flip]  
3. Confirm the clicked cell's state flips (0 ↔ 1) and no neighbors are modified.  

## Verification  
Confirm the clicked cell's state flips (0 ↔ 1) and no neighbors are modified.  

## Constraints / Guardrails  
- Applies to all glyphs (g1/g2/g3).  
- No neighbor interactions.  
- Boundary checks: Clip at board edges, but neighbors are unaffected.  

## Output  
Clicked cell's value flipped (0 ↔ 1), with no changes to neighbors.
