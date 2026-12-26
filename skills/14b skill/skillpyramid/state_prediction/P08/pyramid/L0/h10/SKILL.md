---
name: state-prediction-p08-h10
description: |
  Skill for Instance P08
---

### Skill for Instance P08

#### **Glyph g1**
- **Observed Rule (clicked as 0):**  
  When a `g1` cell is clicked and its original value is **0**, it **flips itself** and **flips its right neighbor if that neighbor is 0**.  
  - **Evidence:**  
    - **Trajectory H10 Step 1:** Clicking `E` (g1, value 0) flipped `E` (0→1) and `F` (0→1).  
    - **Trajectory H10 Step 2:** Clicking `B` (g1, value 0) flipped `B` (0→1) but left `C` (1) unchanged.  
  - **Uncertainty:**  
    - No observations for `g1` when clicked as 1. The rule for `g1` when clicked as 1 remains **untested**.

#### **Glyph g3**
- **Observed Rule (clicked as 0):**  
  When a `g3` cell is clicked and its original value is **0**, it **flips itself** and **flips its down-left neighbor if that neighbor is 0**.  
  - **Evidence:**  
    - **Trajectory H10 Step 3:** Clicking `F` (g3, value 0) flipped `F` (0→1) and `H` (0→1).  
  - **Uncertainty:**  
    - No observations for `g3` when clicked as 1. The rule for `g3` when clicked as 1 remains **untested**.

#### **Glyph g2**
- **Observed Rule (clicked as 1):**  
  When a `g2` cell is clicked and its original value is **1**, it **flips itself** and **does not affect any neighbors**.  
  - **Evidence:**  
    - **Trajectory H10 Step 4:** Clicking `G` (g2, value 1) flipped `G` (1→0) with no changes to neighbors.  
  - **Uncertainty:**  
    - No observations for `g2` when clicked as 0. The rule for `g2` when clicked as 0 remains **untested**.

---

### **Application Procedure**
1. **For `g1` (when clicked as 0):**  
   - Flip the clicked cell.  
   - If the **right neighbor** exists and is 0, flip it.  
   - **Example:** Clicking `B` (g1, 0) flips `B` only. Clicking `E` (g1, 0) flips `E` and `F` (if `F` is 0).  

2. **For `g3` (when clicked as 0):**  
   - Flip the clicked cell.  
   - If the **down-left neighbor** exists and is 0, flip it.  
   - **Example:** Clicking `F` (g3, 0) flips `F` and `H` (if `H` is 0).  

3. **For `g2` (when clicked as 1):**  
   - Flip the clicked cell.  
   - No neighbor changes.  
   - **Example:** Clicking `G` (g2, 1) flips `G` only.  

---

### **Unresolved Cases**
- Rules for `g1` (clicked as 1), `g3` (clicked as 1), and `g2` (clicked as 0) are **not tested** in the provided trajectory.  
- The rules are **glyph-specific** and depend on the **original value of the clicked cell**.  
- **Boundary conditions** (e.g., edge cells without neighbors) are handled by clipping at board boundaries.  

This skill applies to any board configuration with the same glyphs and transition rules.
