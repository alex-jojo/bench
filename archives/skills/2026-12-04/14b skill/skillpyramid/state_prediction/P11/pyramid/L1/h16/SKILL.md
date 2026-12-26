---
name: state-prediction-p11-h16
description: |
  Skill for Instance P11 with reused cell toggle operation
---

# Skill for Instance P11

---

#### **Glyph g1**
**Observed Rule:**  
When a **g1** cell is clicked, it toggles its own value (0 ↔ 1) using the shared cell toggle operation.  
- **Evidence:**  
  - **Step 1 (H16):** Clicking **G** (g1, value 0) changed it to **1**.  
  - **Step 4 (H16):** Clicking **F** (g1, value 0) changed it to **1**.  
- **Untested Possibility:**  
  If a **g1** cell is clicked while its value is **1**, it may toggle to **0** (not observed in this trajectory).  

**Application:**  
- Click a **g1** cell.  
  [reuse skill: cell-toggle | when: any click | provides: toggle clicked cell's value]  
- If the original value was **1**, the effect is **untested** (do not assume).  

---

#### **Glyph g3**
**Observed Rule:**  
- If a **g3** cell is clicked, it toggles its own value (0 ↔ 1) using the shared cell toggle operation.  
  - If its original value was **0**, the cell to its **right** (if within bounds) also toggles.  
  - If its original value was **1**, only the clicked cell toggles.  
- **Evidence:**  
  - **Step 2 (H16):** Clicking **H** (g3, value 1) toggled it to **0** (no other changes).  
  - **Step 3 (H16):** Clicking **A** (g3, value 0) toggled **A** to **1** and **B** to **0**.  
- **Boundary Rule:**  
  If the cell is on the rightmost column (e.g., **I**), clicking it when **0** toggles only itself (no cell to the right exists).  

**Application:**  
- Click a **g3** cell.  
  [reuse skill: cell-toggle | when: any click | provides: toggle clicked cell's value]  
  - If the original value was **0**, toggle the cell to the right (if valid).  

---

#### **Glyph g2**
**Observations:**  
No **g2** cells were clicked in the provided trajectory.  
- **No evidence** to infer transition rules for **g2**.  
- **Untested Possibility:**  
  Any rule (e.g., toggling itself, neighbors, or conditional behavior) remains **unconfirmed**.  

**Application:**  
- **No rule** can be applied for **g2** based on this trajectory.  

---

### Summary  
- **g1** and **g3** now use the shared **cell-toggle** skill for self-value inversion.  
- **g3** includes an additional rule to toggle the cell to the right when its original value was **0**.  
- **g2** remains unchanged due to lack of observed data.  
- All changes occur **simultaneously** using the **original board state**.  
- **Boundary clipping** ensures no out-of-bounds modifications.  

**Trajectory ID:** H16  
**Uncertainty Note:** Rules for **g2** and untested cases for **g1** and **g3** remain speculative.
