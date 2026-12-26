---
name: state-prediction-p07-h18
description: |
  Skill for Instance P07
---

### Skill for Instance P07

#### **Glyph g1**  
**Evidence**:  
- Clicking **C** (g1) when it was **0** flipped only **C** (step 1 and step 5).  
- Clicking **C** (g1) when it was **1** flipped **C** and **G** (step 3).  
- Clicking **G** (g1) when it was **0** had no effect (step 4).  
- Clicking **I** (g1) when it was **0** flipped **I** (step 2 and step 7).  

**Rule**:  
When a **g1** cell is clicked:  
- If the clicked cell is **0**, flip it.  
- If the clicked cell is **1**, flip it and the cell **two rows below and two columns to the left** (if within bounds).  

**Application**:  
- For a clicked **g1** cell at position (row, col):  
  - If value is **0**, flip it.  
  - If value is **1**, flip it and the cell at (row+2, col-2) (if row+2 ≤ 3 and col-2 ≥ 1).  

---

#### **Glyph g2**  
**Evidence**:  
- Clicking **F** (g2) when it was **1** had no effect (step 6).  

**Rule**:  
When a **g2** cell is clicked:  
- If the clicked cell is **1**, no changes occur.  
- **No data** for when the clicked cell is **0**.  

**Application**:  
- For a clicked **g2** cell at position (row, col):  
  - If value is **1**, do nothing.  
  - If value is **0**, **unknown** behavior (not observed in this trajectory).  

---

#### **Glyph g3**  
**Evidence**:  
- No clicks on **g3** buttons (**B, D, E**) in the provided trajectory.  

**Rule**:  
- **No observed data** to infer rules for **g3**.  

**Application**:  
- Cannot determine transition rules for **g3** based on this trajectory.  

---

### Summary  
- **g1**: Flips itself on 0; flips itself and (row+2, col-2) on 1.  
- **g2**: No effect on 1; 0 behavior unknown.  
- **g3**: No data available.  

**Cited Trajectory**: H18 (steps 1–7).  
**Uncertainty**: Rules for **g2** (0 case) and **g3** are unresolved.
