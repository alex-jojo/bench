---
name: state-prediction-p05-h10
description: |
  Provisional Skill for Instance P05
---

# Provisional Skill for Instance P05

## Glyph g1 (Buttons B, F, H)
**Rule**: Clicking a g1 button toggles the clicked cell and the cell directly below it (if within bounds).  
**Evidence**:  
- In trajectory H10, clicking **F** (g1, position (2,3)) toggled **F** (from 0→1) and **I** (directly below, from 0→1).  
- No other g1 clicks in the trajectory, but this pattern aligns with the rule.  
**Unresolved**: Whether g1 affects other cells (e.g., diagonally) or only the cell below.  

## Glyph g2 (Buttons A, C, G)
**Rule**: Clicking a g2 button toggles the clicked cell itself.  
**Evidence**:  
- In trajectory H10, clicking **G** (g2, position (3,1)) toggled **G** (from 1→0).  
- Clicking **A** (g2, position (1,1)) toggled **A** (from 1→0).  
**Unresolved**: Whether g2 affects neighboring cells under different conditions (e.g., if the cell was 0).  

## Glyph g3 (Buttons D, E, I)
**Rule**: Clicking a g3 button toggles the clicked cell itself.  
**Evidence**:  
- In trajectory H10, clicking **I** (g3, position (3,3)) toggled **I** (from 1→0).  
**Unresolved**: Whether g3 affects adjacent cells under different conditions (e.g., if the cell was 0).  

## Application Procedure
1. **For g1**: When a g1 button is clicked, toggle its cell and the cell directly below (if in bounds).  
2. **For g2/g3**: When a g2 or g3 button is clicked, toggle only the clicked cell.  
3. **Simultaneity**: All changes are applied based on the original board state before the click.  

**Limitations**:  
- g1's rule is inferred from a single example.  
- g2 and g3 rules are supported by observed toggles but lack examples where the cell was 0.  
- No evidence for chained effects or boundary clipping beyond observed cases.
