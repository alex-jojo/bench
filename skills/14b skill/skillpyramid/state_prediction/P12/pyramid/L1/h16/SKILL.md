---
name: state-prediction-p12-h16
description: |
  Transition Rules for Glyphs in Instance P12
---

# Transition Rules for Glyphs in Instance P12

## Glyph g1 (Buttons: B, F, I)
**Rule:** Clicking a g1 cell toggles its value (0 ↔ 1). No neighboring cells are affected.  
**Evidence:**  
- **Step 1:** Clicking I (g1, value 0) → I becomes 1.  
- **Step 4:** Clicking I (g1, value 1) → I becomes 0.  
**Application:**  
[reuse skill: cell-toggle | when: any cell click | provides: toggle clicked cell's value]  
No neighboring cells are affected.  

## Glyph g2 (Buttons: A, D, E)
**Rule:**  
- If the clicked g2 cell is **0**, toggle it and the cell **directly above** (row-1, same column).  
- If the clicked g2 cell is **1**, toggle it and the cell **diagonally up-right** (row-1, column+1).  
**Evidence:**  
- **Step 2:** Clicking E (g2, value 1) → E becomes 0 and C (diagonally up-right) becomes 0.  
- **Step 5:** Clicking D (g2, value 0) → D becomes 1 and A (directly above) becomes 1.  
**Application:**  
1. Check the value of the clicked g2 cell.  
2. [reuse skill: cell-toggle | when: any cell click | provides: toggle clicked cell's value]  
3. If the cell is 0, toggle the cell above (clip at boundaries).  
4. If the cell is 1, toggle the cell diagonally up-right (clip at boundaries).  

## Glyph g3 (Buttons: C, G, H)
**Rule:** Clicking a g3 cell toggles its value (0 ↔ 1). No neighboring cells are affected.  
**Evidence:**  
- **Step 3:** Clicking C (g3, value 1) → C becomes 0.  
- **Step 7:** Clicking G (g3, value 0) → G becomes 1.  
**Application:**  
[reuse skill: cell-toggle | when: any cell click | provides: toggle clicked cell's value]  
No neighboring cells are affected.  

---

### Unresolved Cases
- **g2 boundary behavior:** No evidence of clicks at edges (e.g., row 1 or column 3) to confirm clipping.  
- **g1/g3 consistency:** No evidence of chained interactions or overlapping rules.  
- **Glyph-specific exceptions:** No observations of g1 or g3 affecting neighbors, but single-trajectory data limits certainty.  

**Note:** These rules are inferred from the provided trajectory. Repeated testing on other boards is needed to confirm robustness.
