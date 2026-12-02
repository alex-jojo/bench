---
name: state-prediction-p07-h20
description: |
  Applies glyph-specific toggle rules using a shared cell toggle operation
---

# Transition Rules for Glyphs in the Instance

## Purpose
Applies distinct toggle rules to different glyphs (g1/g2/g3) based on their value, using a shared cell toggle operation for core functionality.

## When to Use
- When applying glyph-specific toggle rules to cells in a 3x3 grid
- As a specialized skill for state transition logic

## Inputs / Expected Context
- Cell identifier (A-I)
- Current state (0 or 1) of the cell before the click
- Glyph type (g1/g2/g3) of the clicked cell

## Workflow
1. [reuse skill: toggle-cell-state | when: cell click | provides: state inversion]
2. **For g1**:  
   - Only apply the cell toggle from step 1. No neighbor interactions.  
3. **For g2**:  
   - Apply cell toggle from step 1.  
   - If not in rightmost column, toggle the cell to the right.  
4. **For g3**:  
   - Apply cell toggle from step 1.  
   - If value is 0: Toggle the cell to the left (if exists).  
   - If value is 1: Toggle the cell to the right (if exists).  

## Verification
- Confirm the clicked cell's value has changed (0 ↔ 1)  
- Validate neighbor toggles match glyph-specific rules  
- Ensure boundary clipping behavior is preserved  

## Constraints / Guardrails
- Only affects the clicked cell directly  
- Neighbor interactions depend on glyph type and value  
- Assumes valid cell identifier (A-I)  
- Applies changes based on pre-click state  

## Output
- Updated cell state (0 ↔ 1) for the clicked cell  
- Optional neighbor state changes per glyph-specific rules
