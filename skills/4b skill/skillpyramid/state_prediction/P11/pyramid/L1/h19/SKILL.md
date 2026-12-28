---
name: state-prediction-p11-h19
description: |
  Skill Output
---

### Skill Output

**Supported Rules:**

#### **Glyph g1**  
- **Rule:** When a cell with glyph `g1` is clicked:  
  - [reuse skill: base-cell-flip | when: clicking g1 | provides: flip the clicked cell]  
  - If the cell is **0**, it becomes **1**, and each neighbor is updated based on the neighbor_table:  
    - (0,0) → 1  
    - (0,1) → 0  
    - (1,0) → 0  
    - (1,1) → 1  
  - If the cell is **1**, it becomes **0**, and each neighbor is updated based on the same neighbor_table.  

**Evidence:**  
- **Step 3 (click A, g1, original 1):** Neighbor B (1) remains 1.  
- **Step 4 (click A, g1, original 0):** Neighbor B (1) becomes 0.  
- **Step 2 (click F, g1, original 1):** Neighbors E (0) and I (0) remain 0.  

#### **Glyph g3**  
- **Rule:** When a cell with glyph `g3` is clicked:  
  - [reuse skill: base-cell-flip | when: clicking g3 | provides: flip the clicked cell]  
  - If the cell is **1**, it becomes **0**, and each neighbor is updated based on the neighbor_table:  
    - (0,0) → 1  
    - (0,1) → 0  
    - (1,0) → 0  
    - (1,1) → 0  
  - If the cell is **0**, it becomes **1**, and neighbors are updated based on the same table.  

**Evidence:**  
- **Step 1 (click H, g3, original 1):** Neighbor G (0) remains 0.  

#### **Glyph g2**  
- **Rule:** Not fully determined from the provided trajectory.  
  - **Unverified Possibility:** When a cell with glyph `g2` is clicked, it may flip based on its value and neighbors, but no explicit evidence exists in the trajectory to confirm specific rules.  
  - **Unresolved Cases:** No clicks on `g2` cells in the trajectory, so no definitive rules can be inferred.  

---

**Application Procedure:**  
1. **For g1:**  
   - [reuse skill: base-cell-flip | when: clicking g1 | provides: flip the clicked cell]  
   - If the cell is **0**, it becomes **1**, and neighbors are updated based on the neighbor_table. If the cell is **1**, it becomes **0**, and neighbors are updated based on the same table.  
2. **For g3:**  
   - [reuse skill: base-cell-flip | when: clicking g3 | provides: flip the clicked cell]  
   - If the cell is **1**, it becomes **0**, and neighbors are updated based on the neighbor_table. If the cell is **0**, it becomes **1**, and neighbors are updated based on the same table.  
3. **For g2:**  
   - No confirmed rules exist in the provided trajectory. Further observations are required to infer the transition rules.  

**Uncertainty:**  
- The rules for `g2` remain unresolved due to lack of explicit data in the trajectory.  
- The neighbor_table for `g2` is not determined by the given observations.  

**Trajectory ID:** H19  
**Terminal Reward:** 0 (goal not matched)  
**Remaining Clicks:** 0 (terminal)
