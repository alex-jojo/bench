---
name: state-prediction-p07-h19
description: |
  Skill for Instance P07
---

### Skill for Instance P07

#### **Glyph g1 (button I, C, G, etc.)**
**Evidence:**  
- Clicking **g1** on **1** (e.g., step 6, button I) flipped the **clicked cell** (I) and the **cell above** (F) from 0 to 1.  
- Clicking **g1** on **1** (step 1, button I) only flipped the **clicked cell** (I) when the **cell above** (F) was 1.  
- Clicking **g1** on **0** (no observed steps in this trajectory).  

**Rule:**  
When a **g1** cell is clicked:  
- If the **clicked cell is 1**, flip **the clicked cell** and **the cell above** (if exists).  
- If the **clicked cell is 0**, flip **the clicked cell** and **the cell below** (if exists).  

**Application:**  
- Clicking a **g1** cell on **1** flips itself and the cell above.  
- Clicking a **g1** cell on **0** flips itself and the cell below.  

**Uncertainty:**  
No observed clicks on **g1** with value **0** in this trajectory. The rule for **g1** on **0** is inferred based on symmetry with the **1** case.

---

#### **Glyph g2 (button F, D, H, etc.)**
**Evidence:**  
- Clicking **g2** on **1** (steps 2, 3) flipped **only the clicked cell** (F, H).  
- Clicking **g2** on **0** (step 7, button F) flipped **only the clicked cell** (F).  

**Rule:**  
When a **g2** cell is clicked, **regardless of its value (0 or 1)**, flip **only the clicked cell**.  

**Application:**  
- Clicking any **g2** cell flips itself, with no effect on neighbors.  

**Uncertainty:**  
No evidence for **g2** on **0** in earlier steps, but the rule is consistent with all observed steps.

---

#### **Glyph g3 (button B, D, etc.)**
**Evidence:**  
- Clicking **g3** on **0** (steps 4, 5) flipped **the clicked cell** (D, B) and **the cell to the left** (if exists).  
- Clicking **g3** on **1** (no observed steps in this trajectory).  

**Rule:**  
When a **g3** cell is clicked:  
- If the **clicked cell is 0**, flip **the clicked cell** and **the cell to the left** (if exists).  
- If the **clicked cell is 1**, flip **only the clicked cell**.  

**Application:**  
- Clicking a **g3** cell on **0** flips itself and the left neighbor.  
- Clicking a **g3** cell on **1** flips only itself.  

**Uncertainty:**  
No observed clicks on **g3** with value **1** in this trajectory. The rule for **g3** on **1** is inferred as a default.  

---

### Summary of Rules  
- **g1**: Clicking 1 → self + above; clicking 0 → self + below.  
- **g2**: Always flip self.  
- **g3**: Clicking 0 → self + left; clicking 1 → self.  

**Trajectory Support:**  
- **g1**: Steps 1, 6 (H19).  
- **g2**: Steps 2, 3, 7 (H19).  
- **g3**: Steps 4, 5 (H19).  

**Unresolved Cases:**  
- **g1** on 0 and **g3** on 1 are inferred but not observed in this trajectory.
