---
name: state-prediction-p03-h18
description: |
  Apply state-transition rules for glyphs g1, g2, and g3, focusing on cell value flipping as a foundational operation.
---

# Skill: State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Apply state-transition rules for glyphs g1, g2, and g3, focusing on cell value flipping as a foundational operation.

## When to Use  
- When a cell is clicked and its value needs to be toggled.  
- As a base operation for higher-level skills that handle neighbor effects.  

## Inputs / Expected Context  
- The clicked cell's current value (0 or 1).  
- The cell's glyph (g1, g2, or g3) for identification.  

## Workflow  
[reuse skill: cell-value-flip | when: cell clicked | provides: flip clicked cell's value]  

## Verification  
- Confirm the cell's value has flipped (0 ↔ 1) after the operation.  
- Ensure no unintended changes to neighboring cells.  

## Constraints / Guardrails  
- Applies to all glyphs (g1, g2, g3) uniformly.  
- Does not handle neighbor interactions or boundary conditions.  
- Assumes the clicked cell is within board bounds.  

## Output  
The clicked cell's value is flipped (0 ↔ 1), with no changes to neighboring cells.
