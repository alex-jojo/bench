---
name: state-prediction-p03-h17
description: |
  Skill for Instance P03
---

# Skill for Instance P03

## Glyph g1
**Rule:** Clicking a g1 toggles the clicked cell and the cell diagonally down-right (if it exists).  
**Evidence:**  
- Trajectory H17, step 6: Clicking B (g1, value 0) toggled B (row 1, column 2) and F (row 2, column 3).  
**Application:** When clicking a g1, toggle the cell itself and the cell at (row+1, column+1), if within bounds.

---

## Glyph g2
**Rule:**  
- If the clicked cell has value **1**, toggle the cell **above** (if exists) and the clicked cell.  
- If the clicked cell has value **0**, toggle the cell **to the left** (if exists) and the clicked cell.  
**Evidence:**  
- Trajectory H17, step 1: Clicking C (g2, value 1) toggled B (left) and C. (No cell above in row 1.)  
- Trajectory H17, step 5: Clicking F (g2, value 1) toggled C (above) and F.  
- Trajectory H17, step 7: Clicking F (g2, value 0) toggled E (left) and F.  
**Application:** Check the clicked cell's value. If 1, toggle above and itself. If 0, toggle left and itself. Clip at boundaries.

---

## Glyph g3
**Rule:** Clicking a g3 toggles the clicked cell and the cell to the **left** (if exists). If no left cell (column 1), toggle the cell to the **right** instead.  
**Evidence:**  
- Trajectory H17, step 2: Clicking E (g3, value 1) toggled D (left) and E.  
- Trajectory H17, step 3: Clicking G (g3, value 1) toggled F (right) and G. (No left cell in column 1.)  
- Trajectory H17, step 4: Clicking D (g3, value 1) toggled E (right) and D. (No left cell in column 1.)  
**Application:** Toggle the clicked cell and its left neighbor if possible; otherwise, toggle the right neighbor.

---

## Unresolved Cases
- **g2** rules are inferred from two distinct value-dependent behaviors (value 0 vs. 1). Additional data points would clarify if this pattern generalizes.  
- **g1** has only one observed click; further examples are needed to confirm the diagonal toggle rule.  
- **g3** behavior at board boundaries (e.g., column 1) is supported, but interactions with other glyphs remain untested.
