---
name: state-prediction-p03-h01
description: |
  State-Transition Rules for Instance P03
---

# State-Transition Rules for Instance P03

## Glyph g1
**Evidence**: Clicking buttons with glyph g1 (B, H, I) in the trajectory only flips the clicked cell.  
- **Step 3**: Clicking I (g1, value 1) → I becomes 0.  
- **Step 5**: Clicking H (g1, value 1) → H becomes 0.  
**Rule**: Clicking a g1 cell flips its own value (0 ↔ 1). No neighbors are affected.  

## Glyph g2
**Evidence**: Clicking buttons with glyph g2 (A, C, F) only flips the clicked cell.  
- **Step 4**: Clicking C (g2, value 0) → C becomes 1.  
**Rule**: Clicking a g2 cell flips its own value (0 ↔ 1). No neighbors are affected.  

## Glyph g3
**Evidence**: Clicking buttons with glyph g3 (D, E, G) only flips the clicked cell.  
- **Step 1**: Clicking E (g3, value 1) → E becomes 0.  
- **Step 2**: Clicking G (g3, value 0) → G becomes 1.  
- **Step 7**: Clicking D (g3, value 1) → D becomes 0.  
**Rule**: Clicking a g3 cell flips its own value (0 ↔ 1). No neighbors are affected.  

## Application Procedure
For any button click:  
1. Identify the glyph of the clicked cell.  
2. Flip the value of the clicked cell (0 ↔ 1).  
3. No other cells are modified.  

**Uncertainty**: The observed data does not provide evidence of neighbor effects for any glyph. Rules involving neighbors remain untested.
