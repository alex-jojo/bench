---
name: state-prediction-p05-h18
description: |
  Skill for Instance P05
---

# Skill for Instance P05

## Glyph g1
**Rule**: When a cell with glyph g1 is clicked and its value is 0, toggle the cell itself and the cell directly below it (if within bounds). If the cell is on the bottom row, only toggle itself.  
**Evidence**:  
- Step 5: Clicking F (g1) when it was 0 toggled F (from 0→1) and I (from 0→1) below.  
- Step 6: Clicking B (g1) when it was 0 toggled B (from 0→1) and E (from 0→1) below.  
**Unresolved**: No observed behavior for g1 when clicked on a 1.  

## Glyph g2  
**Rule**: When a cell with glyph g2 is clicked, toggle the cell itself regardless of its current value.  
**Evidence**:  
- Step 2: Clicking G (g2) when it was 0 toggled G (from 0→1).  
- Step 4: Clicking G (g2) when it was 1 toggled G (from 1→0).  
- Step 7: Clicking A (g2) when it was 0 toggled A (from 0→1).  
- Step 8: Clicking C (g2) when it was 1 toggled C (from 1→0).  
**Unresolved**: No edge cases (e.g., board boundaries) tested for g2.  

## Glyph g3  
**Rule**: When a cell with glyph g3 is clicked and its value is 1, toggle the cell itself and the cell directly to the right (if within bounds). If the cell is on the rightmost column, only toggle itself.  
**Evidence**:  
- Step 1: Clicking E (g3) when it was 1 toggled E (from 1→0) and F (from 0→1) to the right.  
- Step 3: Clicking I (g3) when it was 1 toggled I (from 1→0) only (no cell to the right).  
**Unresolved**: No observed behavior for g3 when clicked on a 0.  

## Application Procedure  
To predict the board after a click:  
1. Identify the glyph of the clicked cell.  
2. Check the cell’s value before the click.  
3. Apply the corresponding rule for the glyph and value.  
4. For toggles, ensure changes are applied simultaneously using the original board state.  
5. Clip changes at board boundaries (e.g., no cell below bottom row, no cell right of column 3).  

**Note**: Rules are inferred from the trajectory H18. Unresolved cases (e.g., g1/g3 on 1, g3 on 0) require further testing.
