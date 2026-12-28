---
name: state-prediction-p07-h14
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

# Base Cell Flip for Glyphs g1/g2/g3

## Purpose  
Applies the base cell-flip rule to cells with glyphs g1, g2, or g3, toggling the clicked cell (0↔1) without affecting neighbors.

## When to Use  
Any glyph (g1/g2/g3) is clicked, and the cell's state needs to be toggled.

## Inputs / Expected Context  
- Clicked cell's glyph (g1/g2/g3).  
- Clicked cell's original value (0 or 1).  

## Workflow  
[reuse skill: base-cell-flip | when: clicking a cell with glyph g1/g2/g3 | provides: toggles clicked cell (0↔1) and leaves neighbors unchanged]

## Verification  
Confirm the clicked cell's state flips (0 ↔ 1) and no neighbors are modified.

## Constraints / Guardrails  
- Applies to all glyphs (g1/g2/g3).  
- No neighbor interactions.  
- Boundary checks: Clip at board edges, but neighbors are unaffected.  

## Output  
Clicked cell's value flipped (0 ↔ 1), with no changes to neighbors.
