---
name: state-prediction-p07-h15
description: |
  Skill for Instance P07
---

### Skill for Instance P07

#### Glyph g2
**Evidence**:  
- Clicking **F** (g2, value 0) flipped it to 1.  
- Clicking **H** (g2, value 1) flipped it to 0.  

**Rule**:  
When a **g2** cell is clicked, it **flips its own value** (0→1 or 1→0), regardless of its original state. No other cells are affected.  

**Application**:  
- Clicking any **g2** cell toggles its state independently.  

---

#### Glyph g3  
**Evidence**:  
- Clicking **E** (g3, value 1):  
  - **E** flipped from 1→0.  
  - **D** (left neighbor) flipped from 0→1.  
- Clicking **D** (g3, value 1):  
  - **D** flipped from 1→0.  
- Clicking **B** (g3, value 1):  
  - **D** (down-left) and **E** (down) flipped from 0→1.  

**Rule**:  
When a **g3** cell is clicked:  
- The **clicked cell flips its own value** (0→1 or 1→0).  
- If the **clicked cell was 1**, it also flips **its left neighbor** (if exists) and **its down neighbor** (if exists).  

**Application**:  
- Clicking a **g3** cell toggles its own value.  
- If the clicked **g3** cell was 1, it also toggles:  
  - The **left neighbor** (if within bounds).  
  - The **down neighbor** (if within bounds).  

**Unresolved Cases**:  
- The rule for **g3** may depend on the clicked cell’s original value and neighbor positions, but the evidence does not clarify whether the neighbor’s original value (0 or 1) affects the outcome.  

---

#### Glyph g1  
**Evidence**:  
- No **g1** cells were clicked in the trajectory.  
- The **g1** cells (G and I) remained unchanged throughout the steps.  

**Rule**:  
**Unknown**. No observations were made for **g1** cells in this trajectory.  

**Application**:  
- Cannot be determined from this data. Further observations are required.  

---

### Summary  
- **g2**: Toggles self only.  
- **g3**: Toggles self and left/down neighbors (if exists) when clicked and was 1.  
- **g1**: No data available.  

**Trajectory ID**: H15  
**Uncertainty**: The **g3** rule’s dependency on neighbor values and exact stencils (e.g., left/down) is inferred from limited examples.
