---
name: state-prediction-p10-h01
description: |
  Skill: Glyph-specific transition rules with cell toggle base operation
---

# Glyph-specific Transition Rules

## Purpose
Apply glyph-specific transition rules using a shared cell toggle operation as the foundational action.

## When to Use
- When applying transition rules for glyphs g1, g2, and g3
- As a specialized skill for glyph-specific behavior

## Inputs / Expected Context
- The clicked cell's glyph (g1, g2, or g3)
- The cell's current value (0 or 1)
- The cell's position on the board (for boundary checks)

## Workflow
1. **For g1**:  
   [reuse skill: toggle-cell-value | when: g1 cell clicked | provides: cell toggle]  
   Toggle the cell and its left/right neighbors.  
   - If left neighbor exists, toggle it  
   - If right neighbor exists, toggle it  

2. **For g2**:  
   [reuse skill: toggle-cell-value | when: g2 cell clicked | provides: cell toggle]  
   Toggle the cell itself.  

3. **For g3**:  
   [reuse skill: toggle-cell-value | when: g3 cell clicked | provides: cell toggle]  
   Toggle the cell and its left neighbor:  
   - If left neighbor exists, toggle it  

## Verification
- Confirm the clicked cell's value has changed (0 ↔ 1)  
- Ensure neighboring cells are toggled according to glyph-specific rules  
- Validate boundary conditions prevent out-of-bounds access  

## Constraints / Guardrails
- Only affects the clicked cell and its neighbors as defined by glyph rules  
- Respects board boundaries (no wrap-around)  
- Must be applied simultaneously with other cell changes  
- Cannot be used independently of glyph-specific neighbor rules  

## Output
The clicked cell and its neighbors are toggled according to glyph-specific rules, with the cell toggle operation reused from the canonical skill.
