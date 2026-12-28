---
name: state-prediction-p09-h20
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3 with base cell flip delegation
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Defines state transitions for glyphs g1, g2, and g3, delegating core cell-flip operations to a reusable base skill.

## When to Use  
- When applying state transitions for glyphs g1, g2, and g3 based on click actions.  
- As a specialized implementation of the base cell-flip operation.  

## Inputs / Expected Context  
- A cell with a defined glyph (g1, g2, or g3).  
- The cell's current value (0 or 1).  
- The cell's position (row and column) for neighbor calculations.  

## Workflow  
1. Identify the clicked cell's glyph and its original value.  
2. [reuse skill: cell-flip-base | when: cell clicked | provides: flip clicked cell]  
3. For glyph g2:  
   - After flipping the clicked cell, flip the left neighbor (if exists).  

## Verification  
- Confirm the clicked cell's value has toggled (0→1 or 1→0).  
- Ensure no neighboring cells are modified unless explicitly handled (e.g., for g2).  
- Validate that all changes are applied simultaneously based on original states.  

## Constraints / Guardrails  
- No neighbor modifications unless explicitly defined for glyph g2.  
- Assumes the clicked cell is within bounds and has no out-of-range neighbors.  
- Delegates core flip operation to "cell-flip-base" for consistency and reusability.  

## Output  
The clicked cell's value is flipped (0→1 or 1→0), with additional left-neighbor flips for glyph g2.
