---
name: state-prediction-p09-h08
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3 with base cell flip reuse
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose
Applies state transitions for glyphs g1, g2, and g3 by delegating core cell flipping to a reusable base skill and applying glyph-specific neighbor rules.

## When to Use
- When a cell with glyph g1, g2, or g3 is clicked and state transitions need to be applied according to glyph-specific rules.
- As a specialized implementation of the base cell-flip operation with neighbor modifications.

## Inputs / Expected Context
- A cell with a defined glyph (g1, g2, or g3).
- The cell's current value (0 or 1).
- Original board state for neighbor calculations.

## Workflow
1. Identify the clicked cell's glyph and its original value.
2. Apply the corresponding rule for the glyph:
   - For **g1**:  
     [reuse skill: cell-flip-base | when: clicked cell is g1 | provides: cell flip]  
     - If 0 → flip to 1, update **up** and **left** neighbors.  
     - If 1 → flip to 0, update **right** and **down** neighbors.  
   - For **g2**:  
     [reuse skill: cell-flip-base | when: clicked cell is g2 | provides: cell flip]  
     - If 0 → flip to 1, update **down** and **right** neighbors.  
     - If 1 → flip to 0, update **right** and **down** neighbors.  
   - For **g3**:  
     [reuse skill: cell-flip-base | when: clicked cell is g3 | provides: cell flip]  
     - If 0 → flip to 1, update **up** and **right** neighbors.  
     - If 1 → flip to 0, update **down** and **left** neighbors.  
3. For each affected neighbor, use the original values of the clicked cell and the neighbor to determine the new value based on the neighbor_table (00 → 0, 01 → 1, 10 → 0, 11 → 0).  
4. Apply all changes simultaneously using the original board state.  

## Verification
- Confirm the clicked cell's value has been flipped (0→1 or 1→0) via the base skill.  
- Ensure glyph-specific neighbor modifications are applied correctly based on the original board state.  
- Validate that neighbor updates follow the neighbor_table rules using original values.  

## Constraints / Guardrails
- Cell flip operation is delegated to cell-flip-base, which does not modify neighbors.  
- Neighbor modifications are applied only according to glyph-specific rules.  
- Assumes the clicked cell is within bounds and has valid neighbors for the specified stencil.  
- No conflicting rules between base skill and glyph-specific implementations.  

## Output
The clicked cell's value is flipped (0→1 or 1→0) via the base skill, with glyph-specific neighbor modifications applied based on the original board state.
