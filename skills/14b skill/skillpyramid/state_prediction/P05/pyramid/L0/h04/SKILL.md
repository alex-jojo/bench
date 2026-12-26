---
name: state-prediction-p05-h04
description: |
  Skill for Instance P05
---

### Skill for Instance P05

#### Glyph g1
**Observed Behavior**:  
- Clicking **g1** (button F in step 3) when it was **0** flipped **F** and the cell **below** (I).  
  - **Before**: F=0, I=1  
  - **After**: F=1, I=0  

**Rule**:  
When a **g1** cell is clicked and its original value is **0**, it flips **itself** and the **cell directly below** (if in bounds).  
- **Application**: For any g1 cell, if it is 0, flip itself and the cell below (row+1, same column).  

**Evidence**:  
- Step 3 of trajectory H04: Clicking F (g1, value 0) flipped F and I.  

**Unresolved Cases**:  
- No evidence for g1 when clicked with value 1.  

---

#### Glyph g2
**Observed Behavior**:  
- Clicking **g2** (button G in step 2) when it was **0** flipped **G** only.  
  - **Before**: G=0  
  - **After**: G=1  
- Clicking **g2** (button G in step 5) when it was **0** flipped **E** (above) and **F** (diagonally right).  
  - **Before**: G=0, E=1, F=0  
  - **After**: G=0, E=0, F=1  

**Rule**:  
When a **g2** cell is clicked and its original value is **0**, it flips **itself** and **the cell above** (if in bounds). However, conflicting evidence exists:  
- Step 2: Only G flipped.  
- Step 5: E and F flipped.  

**Application**:  
- **Default**: Flip the cell and the cell above (if in bounds).  
- **Uncertainty**: The effect on F in step 5 may involve additional rules or position-specific behavior.  

**Evidence**:  
- Step 2: Clicking G (g2, value 0) flipped only G.  
- Step 5: Clicking G (g2, value 0) flipped E and F.  

**Unresolved Cases**:  
- Inconsistent behavior for g2 when clicked with value 0. Further data is needed to confirm the exact rule.  

---

#### Glyph g3
**Observed Behavior**:  
- Clicking **g3** (button E in step 1) when it was **1** flipped **E** and the **cell to the right** (F).  
  - **Before**: E=1, F=1  
  - **After**: E=0, F=0  
- Clicking **g3** (button E in step 4) when it was **0** flipped **E** and **F**.  
  - **Before**: E=0, F=1  
  - **After**: E=1, F=0  

**Rule**:  
When a **g3** cell is clicked, it always flips **itself** and the **cell to the right** (if in bounds), regardless of its original value.  

**Application**:  
- For any g3 cell, flip itself and the cell to the right (same row, column+1).  

**Evidence**:  
- Step 1 and step 4 of trajectory H04: Clicking E (g3) flipped E and F in both cases.  

**Unresolved Cases**:  
- No evidence for g3 when clicked with value 1 in a different context.  

---

### Summary of Rules  
- **g1**: Flip self and cell below (if in bounds) when clicked with value 0.  
- **g2**: Flip self and cell above (if in bounds) when clicked with value 0 (inconsistent behavior observed).  
- **g3**: Always flip self and cell to the right (if in bounds).  

**Note**: The rule for **g2** remains uncertain due to conflicting observations. Further testing is recommended.
