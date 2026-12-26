---
name: state-prediction-p09-h07
description: |
  Skill for Instance P09
---

### Skill for Instance P09

#### Glyph g1
**Evidence**:  
- Clicking **E** (g1) on value **0** flipped only the cell **E** (step 1).  
- Clicking **D** (g1) on value **1** flipped **D** and its right neighbor **E** (step 3).  
- Clicking **D** (g1) on value **0** flipped only **D** (step 4).  

**Rule**:  
When a **g1** cell is clicked:  
- If the cell was **0**, flip only the cell itself.  
- If the cell was **1**, flip the cell and its **right neighbor** (if within bounds).  

**Application**:  
For any **g1** cell, check its value before the click. If **0**, flip only the cell. If **1**, flip the cell and its right neighbor (if it exists).  

---

#### Glyph g2
**Evidence**:  
- Clicking **A** (g2) on value **0** flipped only **A** (step 2).  
- Clicking **F** (g2) on value **0** flipped **F** and its **left neighbor** **E** (step 5).  

**Rule**:  
When a **g2** cell is clicked:  
- If the cell was **0**, flip the cell and its **left neighbor** (if within bounds).  

**Application**:  
For any **g2** cell, check its value before the click. If **0**, flip the cell and its left neighbor (if it exists).  

---

#### Glyph g3  
**Evidence**:  
No clicks on **g3** (buttons **B**, **G**, **H**) were recorded in the trajectory.  

**Rule**:  
**Unresolved**. No observations in the provided trajectory determine the behavior of **g3**. Further data is required to infer its rules.  

---

### Summary  
The rules for **g1** and **g2** are supported by the trajectory, while **g3** remains undetermined. Apply the rules for **g1** and **g2** as described, and note that **g3** behavior is unknown in this context.
