---
name: state-prediction-p05-h07
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

### Skill: State-Transition Rules for Glyphs g1, g2, and g3

---

#### **Glyph g1**
**Evidence from Trajectory H07:**
- **Step 1**: Clicking **F (g1)** on **0** flipped **F** and its **down neighbor (I)**.  
  - Original: F=0, I=0 → New: F=1, I=1.  
- **Step 5**: Clicking **B (g1)** on **1** flipped **B** only.  
  - Original: B=1 → New: B=0.  

**Rule for g1:**
- **If clicked on 0**: Flip the **clicked cell** and its **down neighbor** (if within bounds).  
- **If clicked on 1**: Flip the **clicked cell only**.  

---

#### **Glyph g2**
**Evidence from Trajectory H07:**
- **Step 2**: Clicking **A (g2)** on **1** flipped **A** only.  
  - Original: A=1 → New: A=0.  
- **Step 4**: Clicking **C (g2)** on **0** flipped **C** only.  
  - Original: C=0 → New: C=1.  
- **Step 6**: Clicking **C (g2)** on **1** flipped **C** only.  
  - Original: C=1 → New: C=0.  

**Rule for g2:**
- **Regardless of clicked value (0 or 1)**: Flip the **clicked cell only**.  

---

#### **Glyph g3**
**Evidence from Trajectory H07:**
- **Step 3**: Clicking **I (g3)** on **1** flipped **I** only.  
  - Original: I=1 → New: I=0.  
- **Step 7**: Clicking **D (g3)** on **1** flipped **D**, its **right neighbor (E)**, and **I (diagonally down-right)**.  
  - Original: D=1, E=0, I=0 → New: D=0, E=1, I=1.  

**Rule for g3:**
- **If clicked on 1**: Flip the **clicked cell**, its **right neighbor**, and the **diagonally down-right neighbor** (if within bounds).  
  - **Note**: Inconsistent behavior observed for **I (g3)** in Step 3, where the diagonally down-right neighbor (out of bounds) was not flipped. This may indicate the rule applies only when the diagonally down-right neighbor exists.  

---

### Application Procedure
1. **Identify the glyph** of the clicked button.  
2. **Check the original value** of the clicked cell (0 or 1).  
3. **Apply the corresponding rule** for the glyph:  
   - **g1**: Flip self and down neighbor (if clicked on 0), or self only (if clicked on 1).  
   - **g2**: Flip self only.  
   - **g3**: Flip self, right neighbor, and diagonally down-right neighbor (if within bounds).  

---

### Unresolved Cases
- **g3**: The effect on **I (g3)** in Step 3 contradicts the proposed rule, as the diagonally down-right neighbor does not exist. This may require additional data to confirm whether the rule applies only when the neighbor is valid.  
- **g3**: The effect on **I** in Step 7 may involve an untested interaction (e.g., indirect influence), which is not fully explained by the current evidence.  

---

### Summary
The rules for g1 and g2 are well-supported by the trajectory, while g3's rule has an edge case that requires further validation. The skill is applicable to boards with similar glyph arrangements and boundary conditions.
