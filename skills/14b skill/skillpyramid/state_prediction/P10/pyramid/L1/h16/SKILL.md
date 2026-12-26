---
name: state-prediction-p10-h16
description: |
  Skill for Instance P10 with shared toggle operation
---

# Skill for Instance P10

---

#### **Glyph g1**
**Evidence**:  
- Clicking **B** (g1) when it was **1** caused the **down neighbor (E)** to flip from **1 → 0**.  
- Clicking **D** (g1) when it was **1** caused **no change** to the **down neighbor (E)** (which was **0**).  

**Rule**:  
When a **g1** cell is clicked and its value is **1**, the **clicked cell flips** (1 → 0) and the **down neighbor is set to 0** (regardless of its original value).  

**Application**:  
- Identify the clicked **g1** cell.  
- If the cell was **1**:  
  - [reuse skill: toggle-clicked-cell-value | when: cell value is 1 | provides: toggle cell value]  
  - Set the **down neighbor** to **0** (clip at board boundaries).  

**Uncertainty**:  
No data exists for **g1** when clicked on **0**.  

---

#### **Glyph g3**  
**Evidence**:  
- Clicking **C** (g3) when it was **0** caused the **left neighbor (B)** and **down neighbor (E)** to flip from **0 → 1**.  
- Clicking **I** (g3) when it was **1** caused only the **clicked cell** to flip from **1 → 0**.  

**Rule**:  
When a **g3** cell is clicked:  
- If the cell was **0**:  
  - Flip the **clicked cell** and **left/down neighbors** (clip at board boundaries).  
- If the cell was **1**:  
  - Flip only the **clicked cell**.  

**Application**:  
- Identify the clicked **g3** cell.  
- If the cell was **0**:  
  - [reuse skill: toggle-clicked-cell-value | when: cell value is 0 | provides: toggle cell value]  
  - Flip the **left/down neighbors** (clip at board boundaries).  
- If the cell was **1**:  
  - [reuse skill: toggle-clicked-cell-value | when: cell value is 1 | provides: toggle cell value]  

**Uncertainty**:  
No data exists for **g3** when clicked on **0** in corner positions (e.g., **I** is a corner, but only **C** was clicked on **0** in this trajectory).  

---

#### **Glyph g2**  
**Evidence**:  
No clicks on **g2** (buttons **E**, **F**, **G**) occurred in the trajectory.  

**Rule**:  
**Unknown**. No observations are available to infer the transition rules for **g2**.  

**Application**:  
Cannot be determined from the provided data.  

---

### Summary  
- **g1** and **g3** rules are partially inferred from the trajectory.  
- **g2** rules remain unresolved due to lack of evidence.  
- Apply rules **only** for **g1** and **g3** as described, and avoid assumptions about **g2**.  
- The core toggle operation for clicked cells is now delegated to the [reuse skill: toggle-clicked-cell-value | when: cell value is 0 or 1 | provides: toggle cell value].  

**Trajectory IDs**: H16 (observed transitions for g1 and g3).
