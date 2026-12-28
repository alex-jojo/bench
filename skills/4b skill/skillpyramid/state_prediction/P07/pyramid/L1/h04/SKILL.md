---
name: state-prediction-p07-h04
description: |
  Skill: Button Click Transition Rules using base cell flip mechanism
---

# Button Click Transition Rules

## Purpose  
Applies the base cell flip rule to toggle clicked cells regardless of glyph type.

## When to Use  
Any glyph (g1/g2/g3) is clicked, and the cell's state needs to be toggled.

## Inputs / Expected Context  
- Clicked cell's glyph (g1/g2/g3).  
- Clicked cell's original value (0 or 1).  

## Workflow  
[reuse skill: base-cell-flip | when: any glyph clicked | provides: cell value toggle]  

## Verification  
Confirm the clicked cell's state flips (0 ↔ 1) and no neighbors are modified.

## Constraints / Guardrails  
- Applies to all glyphs (g1/g2/g3).  
- No neighbor interactions.  
- Boundary checks: Clip at board edges, but neighbors are unaffected.  

## Output  
Clicked cell's value flipped (0 ↔ 1), with no changes to neighbors.
