---
name: state-prediction-p09-h13
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3 using base cell flip operation
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Applies standardized cell-flip behavior for glyphs g1, g2, or g3, delegating core operations to a reusable base skill.

## When to Use  
- When handling state transitions for glyphs g1, g2, or g3.  
- As a specialized implementation of the base cell-flip operation.  

## Inputs / Expected Context  
- A cell with a defined glyph (g1, g2, or g3).  
- The cell's current value (0 or 1).  

## Workflow  
1. Identify the clicked cell's glyph.  
2. [reuse skill: cell-flip-base | when: glyph is g1, g2, or g3 | provides: cell value flip with no neighbor changes]  
3. Apply the base skill's operation to flip the cell's value.  
4. Leave all neighboring cells unchanged.  

## Verification  
- Confirm the clicked cell's value has toggled (0→1 or 1→0).  
- Ensure no neighboring cells have been modified.  

## Constraints / Guardrails  
- No neighbor modifications are applied.  
- Applies to all glyphs (g1, g2, g3) regardless of their specific rules.  
- Assumes the clicked cell is within bounds and has no out-of-range neighbors.  

## Output  
The clicked cell's value is flipped (0→1 or 1→0), with no changes to neighboring cells.
