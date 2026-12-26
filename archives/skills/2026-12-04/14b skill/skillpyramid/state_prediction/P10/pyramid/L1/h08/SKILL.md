---
name: state-prediction-p10-h08
description: |
  Skill for Instance P10 with atomic toggle reuse
---

### Skill for Instance P10

#### **g1 (Glyph g1)**  
**Rule:** Clicking a g1 cell triggers [reuse skill: toggle-cell-value | when: cell clicked | provides: toggle self value]. No other cells are affected.  
**Evidence:**  
- In trajectory H08, clicking **B (g1)** when it was **1** (step 2) changed it to **0**.  
- Clicking **B (g1)** again when it was **0** (step 4) changed it to **1**.  
- Clicking **D (g1)** when it was **1** (step 7) changed it to **0**.  
**Application:**  
- For any g1 cell, clicking it triggers the [reuse skill: toggle-cell-value | when: cell clicked | provides: toggle self value] operation.  

---

#### **g2 (Glyph g2)**  
**Rule:** Clicking a g2 cell triggers [reuse skill: toggle-cell-value | when: cell clicked | provides: toggle self value] **only if the cell is 0**. If the cell is **1**, the effect is **untested** (no evidence in the trajectory).  
**Evidence:**  
- In trajectory H08, clicking **F (g2)** when it was **0** (step 5) changed it to **1**.  
**Application:**  
- For a g2 cell, check its value before clicking:  
  - If **0**, trigger [reuse skill: toggle-cell-value | when: cell clicked | provides: toggle self value].  
  - If **1**, the behavior is **unknown** (no observed transitions for g2=1).  

---

#### **g3 (Glyph g3)**  
**Rule:**  
- If the clicked g3 cell is **0**, it triggers [reuse skill: toggle-cell-value | when: cell clicked | provides: toggle self value] **and** toggles the cell to its immediate left (if within bounds).  
- If the clicked g3 cell is **1**, it triggers [reuse skill: toggle-cell-value | when: cell clicked | provides: toggle self value] **only**.  
**Evidence:**  
- Clicking **C (g3)** when it was **0** (step 1) toggled **B (left neighbor)** and **C**.  
- Clicking **I (g3)** when it was **1** (step 3) toggled **I only**.  
**Application:**  
- For a g3 cell, check its value before clicking:  
  - If **0**, trigger [reuse skill: toggle-cell-value | when: cell clicked | provides: toggle self value] **and** toggle the cell to the **left** (e.g., C → B and C).  
  - If **1**, trigger [reuse skill: toggle-cell-value | when: cell clicked | provides: toggle self value] (e.g., I → I).  
- At **board boundaries** (e.g., leftmost column), only the clicked cell is toggled.  

---

### Unresolved Cases  
- **g2 (1 → ?):** No observed transitions for g2 cells with value **1**.  
- **g3 (edge cases):** No test for g3 cells on the **left edge** (e.g., A) when value is **0**.  

This skill applies to all boards with the same glyph rules. Use the above rules to predict transitions for new boards.
