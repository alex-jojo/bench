---
name: state-prediction-p04-h08
description: |
  Transition Rules for Glyphs in Instance P04
---

# Transition Rules for Glyphs in Instance P04

## Glyph g1
**Rule:** Clicking a g1 cell toggles its own value (0→1 or 1→0). No neighboring cells are affected.  
**Evidence:**  
- **Step 1:** Clicked G (g1, value 0) → toggled G from 0→1.  
- **Step 3:** Clicked I (g1, value 1) → toggled I from 1→0.  
**Boundary Behavior:** No effect beyond the board (e.g., clicking a leftmost column g1 cell only toggles itself).  

## Glyph g2
**Rule:** Clicking a g2 cell toggles its own value and the value of the cell to its right. If the cell is in the rightmost column, only itself toggles.  
**Evidence:**  
- **Step 5:** Clicked B (g2, value 1) → toggled B (1→0) and C (1→0).  
**Unresolved Case:** No observed example of clicking a g2 cell with value 0.  

## Glyph g3
**Rule:** Clicking a g3 cell toggles its own value and the value of the cell to its left. If the cell is in the leftmost column, only itself toggles.  
**Evidence:**  
- **Step 2:** Clicked E (g3, value 1) → toggled E (1→0) and D (0→1).  
- **Step 4:** Clicked E (g3, value 0) → toggled E (0→1) and D (1→0).  
**Boundary Behavior:** Clicking a leftmost column g3 cell (e.g., D) would only toggle itself.  

## Application Procedure
To predict the board after a click:  
1. Identify the clicked cell's glyph and its value (0 or 1) before the click.  
2. Apply the glyph-specific rule:  
   - **g1:** Toggle only the clicked cell.  
   - **g2:** Toggle the clicked cell and the cell to its right (if within bounds).  
   - **g3:** Toggle the clicked cell and the cell to its left (if within bounds).  
3. Update all affected cells simultaneously using the original board state.  

**Uncertainty:** The g2 rule is untested for clicks on 0-valued cells. Other rules are supported by multiple observations.
