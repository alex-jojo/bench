---
name: state-prediction-p09-h06
description: |
  Skill: Transition Rules for Glyphs g1, g2, and g3 using base cell-flip operation
---

# Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Applies standardized cell-flip operations for glyphs g1, g2, and g3, delegating neighbor handling to a base skill.

## When to Use  
- When implementing transition rules for glyphs g1, g2, and g3.  
- As a specialized skill that delegates core cell-flip logic to a base operation.  

## Inputs / Expected Context  
- A cell with a defined glyph (g1, g2, or g3).  
- The cell's current value (0 or 1).  
- The original board state for neighbor calculations.  

## Workflow  
1. Identify the clicked cell's glyph and its original value.  
2. [reuse skill: cell-flip-base | when: cell clicked | provides: flipped value with neighbor preservation]  
3. Apply the base skill's operation: flip the cell's value (0→1 or 1→0) and retain neighbor values.  
4. Use the original board state for all calculations to ensure simultaneous updates.  

## Verification  
- Confirm the clicked cell's value has toggled (0→1 or 1→0).  
- Ensure no neighboring cells have been modified.  
- Validate that neighbor values remain unchanged as per the base skill's rules.  

## Constraints / Guardrails  
- Delegates all cell-flip logic to `cell-flip-base`.  
- Assumes the clicked cell is within bounds and has valid neighbors.  
- Applies to all glyphs (g1, g2, g3) uniformly via the base skill.  

## Output  
The clicked cell's value is flipped (0→1 or 1→0), with no changes to neighboring cells.
