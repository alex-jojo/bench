---
name: state-prediction-p05-h17
description: |
  Skill for Instance P05
---

### Skill for Instance P05

#### Glyph g1
**Observed Effects:**
- **Step 1 (click B, 0 → 1):** Clicked cell (B) flips from 0 to 1. Neighbor E (directly below B) flips from 1 to 0.
- **Step 3 (click F, 0 → 1):** Clicked cell (F) flips from 0 to 1. Neighbor E (left of F) flips from 0 to 1, and neighbor I (below F) flips from 0 to 1.
- **Step 5 (click H, 0 → 0):** No change. H was 0, and no neighbors flipped.

**Inferred Rule:**  
When a **g1** cell is clicked and its value is **0**, it flips **itself** and the **cell directly below** (if within bounds). However, in **Step 3**, clicking F (row 2, column 3) also flipped the **left neighbor (E)**, which contradicts this rule. This inconsistency suggests the rule may involve **left and below** neighbors when applicable, but further data is needed to confirm. The **no change in Step 5** (H at row 3, column 2) aligns with the "below" rule, as there is no cell below H.

**Application:**  
- Click a g1 cell with value 0.  
- Flip the clicked cell and the cell **directly below** (if within bounds).  
- If the clicked cell is in the bottom row, only the cell itself is flipped.  
- **Uncertainty:** Step 3's effect on E (left neighbor) may indicate additional neighbors are affected, but this is unconfirmed.

---

#### Glyph g2
**Observed Effect:**
- **Step 2 (click A, 0 → 1):** Clicked cell (A) flips from 0 to 1. No neighbors change.

**Inferred Rule:**  
When a **g2** cell is clicked and its value is **0**, it flips **only itself**. No neighbors are affected.

**Application:**  
- Click a g2 cell with value 0.  
- Flip the clicked cell only.  
- No changes to neighbors.  

---

#### Glyph g3
**Observed Effect:**
- **Step 4 (click D, 0 → 1):** Clicked cell (D) flips from 0 to 1. No neighbors change.

**Inferred Rule:**  
When a **g3** cell is clicked and its value is **0**, it flips **only itself**. No neighbors are affected.

**Application:**  
- Click a g3 cell with value 0.  
- Flip the clicked cell only.  
- No changes to neighbors.  

---

### Summary
- **g1** flips itself and the cell below (if within bounds) when clicked 0. Uncertainty remains about additional neighbors (e.g., left in Step 3).  
- **g2** and **g3** flip only the clicked cell when clicked 0.  
- **Unresolved Cases:** g1's effect on left neighbors (Step 3) and the lack of change in Step 5 (H) require further validation.  

**Cited Trajectory IDs:** H17 (Steps 1, 2, 3, 4, 5).
