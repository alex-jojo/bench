---
name: state-prediction-p09-h15
description: |
  Skill for Instance P09
---

### Skill for Instance P09

#### **Glyph g1**
- **Evidence**: No clicks on any g1 buttons (D, E, I) were recorded in the trajectory.  
- **Conclusion**: The transition rule for **g1** cannot be determined from the provided data. No observations are available to infer its behavior.

---

#### **Glyph g2**
- **Evidence**:
  1. **Step 2**: Clicking **C (g2)** (value 0) flipped **C** (0→1) and **B** (0→1).  
     - **Clicked cell**: Flipped (0→1).  
     - **Left neighbor (B)**: Flipped (0→1).  
  2. **Step 5**: Clicking **A (g2)** (value 1) flipped **A** (1→0). No neighbors changed (no left neighbor for A).  
  3. **Step 6**: Clicking **C (g2)** (value 1) flipped **C** (1→0) and **B** (0→1).  
     - **Clicked cell**: Flipped (1→0).  
     - **Left neighbor (B)**: Flipped (0→1).  

- **Rule**:  
  When a **g2** cell is clicked:  
  - **Always flip the clicked cell**.  
  - **Flip the left neighbor** (if it exists) **regardless of the clicked cell's original value (0 or 1)**.  
  - **No other neighbors** are affected.  
  - **Boundary handling**: If the clicked cell is on the left edge (e.g., A), the left neighbor does not exist, so only the clicked cell is flipped.  

---

#### **Glyph g3**
- **Evidence**:
  1. **Step 1**: Clicking **G (g3)** (value 0) flipped **G** (0→1). No neighbors changed.  
  2. **Step 3**: Clicking **B (g3)** (value 1) flipped **B** (1→0). No neighbors changed.  
  3. **Step 4**: Clicking **H (g3)** (value 1) flipped **H** (1→0). No neighbors changed.  

- **Rule**:  
  When a **g3** cell is clicked:  
  - **Always flip the clicked cell**.  
  - **No neighbors** are affected.  
  - **Boundary handling**: No edge cases apply since no neighbors are modified.  

---

### Application Procedure
- **For g2**: Clicking a **g2** cell flips the cell and its **left neighbor** (if present).  
- **For g3**: Clicking a **g3** cell flips only the cell itself.  
- **For g1**: No rule is known; avoid assumptions.  

**Caveats**:  
- The **g2** rule is inferred from limited data (only two clicks on g2 with different values).  
- The **g1** rule remains **undetermined** due to lack of observations.  
- All changes occur **simultaneously** based on the original board state.  

**Trajectory ID**: H15 (used for all inferences).
