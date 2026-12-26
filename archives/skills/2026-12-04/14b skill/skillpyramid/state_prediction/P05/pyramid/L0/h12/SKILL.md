---
name: state-prediction-p05-h12
description: |
  Skill for Instance P05: Glyph Transition Rules
---

# Skill for Instance P05: Glyph Transition Rules

## Glyph g1 (Buttons B, F, H)
**Observed Rule:**  
When a **g1** cell is **1** before the click, it toggles to **0**, and the cell **directly below** (same column, row+1) toggles.  
- **Evidence:**  
  - Step 3: Clicking **B** (g1) at value `1` toggled **B** to `0` and **E** (below B) from `0` to `1`.  
- **Unconfirmed Cases:**  
  - No observations of **g1** cells with value `0` being clicked.  

**Application:**  
If a **g1** cell is `1` and clicked, toggle it and the cell below (if within bounds). If the cell is `0`, behavior is **unknown**.

---

## Glyph g2 (Buttons A, C, G)
**Observed Rule:**  
When a **g2** cell is **1** before the click, it toggles to **0**. **No neighboring cells** are affected.  
- **Evidence:**  
  - Step 1: Clicking **A** (g2) at value `1` toggled **A** to `0`.  
  - Step 6: Clicking **C** (g2) at value `1` toggled **C** to `0`.  
- **Unconfirmed Cases:**  
  - No observations of **g2** cells with value `0` being clicked.  

**Application:**  
If a **g2** cell is `1` and clicked, toggle it alone. If the cell is `0`, behavior is **unknown**.

---

## Glyph g3 (Buttons D, E, F, I)
**Observed Rule:**  
- If a **g3** cell is **0** before the click, it toggles to **1** (no neighbors affected).  
- If a **g3** cell is **1** before the click, it toggles to **0**, and the cell **to the right** (same row, column+1) toggles. If the right cell is out of bounds, only the clicked cell toggles.  
- **Evidence:**  
  - Step 2: Clicking **I** (g3) at `0` toggled it to `1`.  
  - Step 4: Clicking **D** (g3) at `1` toggled **D** to `0` and **E** (right of D) from `1` to `0`.  
  - Step 5: Clicking **I** (g3) at `1` toggled it to `0` (no right neighbor to affect).  
- **Unconfirmed Cases:**  
  - No observations of **g3** cells with value `0` in positions where a right neighbor exists (e.g., **F** or **E**).  

**Application:**  
- If a **g3** cell is `0`, toggle it alone.  
- If a **g3** cell is `1`, toggle it and the cell to the right (if within bounds).  

---

## Summary of Uncertainty
- **g1** and **g2** rules for `0`-valued cells are **untested**.  
- **g3** rules for `0`-valued cells in positions with right neighbors (e.g., **F**, **E**) are **untested**.  
- All rules are derived from **trajectory H12**, which does not include repeated clicks or alternative scenarios.  

**Use this skill to predict board transitions for new boards, but note that untested cases may require further validation.**
