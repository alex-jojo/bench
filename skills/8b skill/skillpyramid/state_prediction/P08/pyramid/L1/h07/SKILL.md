---
name: state-prediction-p08-h07
description: |
  Skill for P08: Glyph Transition Rules with Reuse
---

# Skill for P08: Glyph Transition Rules with Reuse

## Purpose
Applies glyph-specific transition rules for P08, reusing a foundational toggle operation for cell value flipping.

## When to Use
- When handling glyph-specific transition rules for P08
- After delegating the core cell toggle operation to a reusable skill

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph (g1, g2, or g3)
- The board state before the click
- The `toggle-cell-value` skill for foundational operations

## Workflow
1. **g1:** [reuse skill: toggle-cell-value | when: clicking g1 cell | provides: cell toggle]  
   Flip the clicked cell's value (0↔1) without affecting neighbors.  
2. **g2:** [reuse skill: toggle-cell-value | when: clicking g2 cell | provides: cell toggle]  
   Flip the clicked cell's value (0↔1) without affecting neighbors.  
3. **g3:**  
   - [reuse skill: toggle-cell-value | when: clicking g3 cell | provides: cell toggle]  
     Flip the clicked cell's value (0↔1).  
   - Flip the cell to the right (if exists) using neighbor-specific rules.  
   - If at the rightmost column, ignore the right neighbor.  

## Verification
- Confirm the clicked cell's value has changed for g1/g2/g3  
- Ensure neighboring cells are unaffected for g1/g2  
- Validate right neighbor flips for g3 as per original rules  

## Constraints / Guardrails
- Only affects the clicked cell and its right neighbor (for g3)  
- Respects board boundaries (no changes for out-of-bounds neighbors)  
- Applies regardless of glyph type  
- Does not modify neighboring cells unless specified for g3  

## Output
- The updated board state with glyph-specific changes applied
