---
name: state-prediction-p09-h11
description: |
  Skill for Instance P09
---

### Skill for Instance P09

#### Glyph g1
**Evidence**:  
- **Step 4**: Clicking button **D** (g1, original value 1) flipped **D**, **E**, and **G**.  
  - **D** (row 2, column 1) had right neighbor **E** (row 2, column 2) and down neighbor **G** (row 3, column 1).  
  - After the click, **D**, **E**, and **G** flipped from 1 → 0.  

- **Step 2**: Clicking button **I** (g1, original value 1) flipped only **I**.  
  - **I** (row 3, column 3) has no right or down neighbors (board boundaries).  

**Rule**:  
When a **g1** cell is clicked and its original value is **1**, it flips itself, its **right neighbor**, and its **down neighbor** (if they exist).  

**Application Procedure**:  
- Identify the clicked cell's position.  
- Flip the clicked cell.  
- Flip the right neighbor (if column < 3).  
- Flip the down neighbor (if row < 3).  

---

#### Glyph g3  
**Evidence**:  
- **Step 1**: Clicking **H** (g3, original value 0) flipped only **H** (0 → 1).  
- **Step 3**: Clicking **H** (g3, original value 1) flipped only **H** (1 → 0).  

**Rule**:  
When a **g3** cell is clicked, it flips itself **regardless of its original value** (0 or 1). No neighbors are affected.  

**Application Procedure**:  
- Flip the clicked cell.  

---

#### Glyph g2  
**Evidence**:  
- **No recorded actions** in the provided trajectory involve buttons with **g2** (A, C, F).  
- No changes to cells with **g2** are observed in the trajectory.  

**Rule**:  
**Insufficient data** to determine the transition rule for **g2** from the provided trajectory.  

**Application Procedure**:  
- Cannot be determined from the given observations.  

---

### Summary  
- **g1**: Flips the clicked cell, its right, and down neighbors (if they exist) when the clicked cell is **1**.  
- **g3**: Flips the clicked cell only, regardless of its original value.  
- **g2**: No evidence to infer the rule from the given trajectory.
