---
name: state-prediction-p10-h09
description: |
  Provisional Skill for Instance P10 with atomic toggle reuse
---

### Provisional Skill for Instance P10

#### Glyph g1
**Evidence:**  
- Clicking **B (g1)** when its value was **0** (initial observation: `101111011`) changed it to **1** (after: `111111011`). No other cells changed.  
- No other instances of g1 being clicked with value **1** in the trajectory.  

**Rule:**  
When a **g1** cell is clicked:  
- [reuse skill: toggle-cell-value | when: cell value is 0 | provides: flip to 1]  
**Uncertainty:** The behavior for g1 when clicked on a **1** is untested.  

---

#### Glyph g2
**Evidence:**  
- Clicking **E (g2)** when its value was **1** (before: `111111011`) changed it to **0** (after: `111101011`). No other cells changed.  
- Clicking **F (g2)** when its value was **1** (before: `111101000`) changed it to **0** and also changed **H (row 3, column 2)** from **1** to **0** (after: `111100000`).  

**Rule:**  
When a **g2** cell is clicked:  
- [reuse skill: toggle-cell-value | when: cell value is 1 | provides: flip to 0]  
- If the cell is in **column 3**, also flip the cell in **row 3, column 2** (H).  
**Uncertainty:**  
- The pattern for g2 is inconsistent. Clicking **E (column 2)** did not affect other cells, but clicking **F (column 3)** did. This suggests position-dependent behavior, but further data is needed to confirm.  

---

#### Glyph g3
**Evidence:**  
- Clicking **I (g3)** when its value was **1** (before: `111101011`) changed it to **0** (after: `111101000`). No other cells changed.  
- No other instances of g3 being clicked with value **0** in the trajectory.  

**Rule:**  
When a **g3** cell is clicked:  
- [reuse skill: toggle-cell-value | when: cell value is 1 | provides: flip to 0]  
**Uncertainty:** The behavior for g3 when clicked on a **0** is untested.  

---

### Application Procedure
1. **For g1:**  
   - If the clicked cell is **g1**, use [reuse skill: toggle-cell-value | when: cell value is 0 | provides: flip to 1].  

2. **For g2:**  
   - If the clicked cell is **g2**, use [reuse skill: toggle-cell-value | when: cell value is 1 | provides: flip to 0].  
   - If the cell is in **column 3**, also flip the cell in **row 3, column 2** (H).  
   - Note: This positional rule is inferred from limited evidence and may require further validation.  

3. **For g3:**  
   - If the clicked cell is **g3**, use [reuse skill: toggle-cell-value | when: cell value is 1 | provides: flip to 0].  

**Unresolved Cases:**  
- g1 and g3 behavior when clicked on **1**.  
- g2 behavior when clicked on **0** or when not in column 3.  

**Trajectory Cited:** H09 (steps 1–4).
