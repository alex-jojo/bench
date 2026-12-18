---
name: state-prediction-p03-h04
description: |
  Skill for P03 Instance with toggle-cell reuse
---

# Skill for P03 Instance

## Purpose
Applies glyph-specific toggle rules using the shared `toggle-cell` operation for cell inversion.

## When to Use
When handling cell interactions for the P03 instance, applying glyph-specific toggle logic with the shared `toggle-cell` operation.

## Inputs / Expected Context
- Current board state with cell values (0 or 1)
- Glyph type of the clicked cell (g1, g2, or g3)
- Position of the clicked cell (row and column)

## Workflow
1. **For `g1`**:  
   [reuse skill: toggle-cell | when: g1 clicked | provides: cell toggle]  
   - If the clicked `g1` cell is **1**, toggle the **cell directly below** (if within bounds). If at the **bottom row**, toggle the **cell to the right** (if within bounds).  

2. **For `g2`**:  
   [reuse skill: toggle-cell | when: g2 clicked | provides: cell toggle]  
   - Toggles the clicked `g2` cell regardless of its state.  

3. **For `g3`**:  
   [reuse skill: toggle-cell | when: g3 clicked | provides: cell toggle]  
   - Toggles the clicked `g3` cell regardless of its state.  

## Verification
- Confirm the clicked cell's value is inverted using the original board state.  
- For `g1`, verify neighbor toggling (below or right) when the cell was **1**.  

## Constraints / Guardrails
- Only affects the clicked cell and its neighbors as defined by glyph-specific rules.  
- Applies simultaneously using the original board state.  
- Neighbors are only affected for `g1` when the clicked cell is **1**.  

## Output
- The clicked cell's value is toggled (0 ↔ 1).  
- For `g1`, additional neighbor toggling occurs based on position and state.
