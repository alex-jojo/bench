---
name: state-prediction-p09-h09
description: |
  Skill for Instance P09
---

### Skill for Instance P09

#### **Glyph g1**
- **Observed transitions**:  
  - When clicked cell is **0** (e.g., E in step 2, D in step 7):  
    - **E (0) → flips itself and the cell below (H)**.  
    - **D (0) → flips itself and the cell to the right (E)**.  
  - When clicked cell is **1** (e.g., E in step 3, D in step 5):  
    - **E (1) → flips only itself**.  
    - **D (1) → flips itself and the cell diagonally down-right (H)**.  

- **Inferred rule**:  
  For **g1**, the effect depends on the **clicked cell's state** and **position**:  
  - **If clicked cell is 0**:  
    - **Flips itself and the cell to the right** (if the clicked cell is on the left edge, e.g., D).  
    - **Flips itself and the cell below** (if the clicked cell is in the middle, e.g., E).  
  - **If clicked cell is 1**:  
    - **Flips itself and the cell diagonally down-right** (if possible, e.g., D in step 5).  
    - **Flips only itself** (if the cell diagonally down-right is out of bounds, e.g., E in step 3).  

- **Uncertainty**:  
  The inconsistency in neighbor selection (right vs. down) when clicked cell is 0 suggests position-dependent behavior, which contradicts the rule that "buttons with the same glyph share a transition rule." Further evidence is needed to resolve this ambiguity.

---

#### **Glyph g2**
- **Observed transition**:  
  - Clicking **F (g2, 0)** in step 6:  
    - **F (0) → flips itself and the left neighbor (E)**.  

- **Inferred rule**:  
  For **g2**, when the clicked cell is **0**, it **flips itself and the cell to the left**.  
  - No observations for g2 when clicked cell is **1**, so the rule for this state is **untested**.

---

#### **Glyph g3**
- **Observed transitions**:  
  - Clicking **B (g3, 0)** in step 1:  
    - **B (0) → flips only itself**.  
  - Clicking **G (g3, 0)** in step 4:  
    - **G (0) → flips only itself**.  

- **Inferred rule**:  
  For **g3**, when the clicked cell is **0**, it **flips only itself**.  
  - No observations for g3 when clicked cell is **1**, so the rule for this state is **untested**.

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell.  
2. **Check the clicked cell's state (0 or 1)** before the click.  
3. **Apply the corresponding rule**:  
   - **g1**:  
     - If clicked cell is **0**:  
       - Flip **itself** and **the cell to the right** (if on the left edge) or **the cell below** (if in the middle).  
     - If clicked cell is **1**:  
       - Flip **itself** and **the cell diagonally down-right** (if possible) or **only itself** (if out of bounds).  
   - **g2**:  
     - If clicked cell is **0**:  
       - Flip **itself** and **the cell to the left**.  
   - **g3**:  
     - If clicked cell is **0**:  
       - Flip **only itself**.  

4. **Clip at board boundaries** (no changes outside the grid).  
5. **Update all cells simultaneously** using the original board state.  

---

### **Unresolved Cases**
- **g1** rules for **clicked cell = 1** and **clicked cell = 0** show position-dependent behavior. This may require additional observations to confirm.  
- **g2** and **g3** rules for **clicked cell = 1** are **untested** and require further evidence.  

**Trajectory evidence**:  
- g1: Steps 2, 3, 5, 7 (H09).  
- g2: Step 6 (H09).  
- g3: Steps 1, 4 (H09).
