---
name: state-prediction-p05-h14
description: |
  Skill for Instance P05
---

# Skill for Instance P05

## Glyph g1
**Evidence**:  
- Clicking **g1** when the cell is **0** flips only itself (e.g., step 2: clicking H (0) → H becomes 1).  
- Clicking **g1** when the cell is **1** flips itself and a neighbor:  
  - **Left neighbor** if the cell is in column 2 (e.g., step 4: clicking B (1) → B and A flipped).  
  - **Below neighbor** if the cell is in column 3 (e.g., step 3: clicking F (1) → F and I flipped).  

**Application**:  
When clicking a **g1** cell:  
- If the cell is **0**, flip it.  
- If the cell is **1**, flip it and the cell to its **left** (if column 2) or **below** (if column 3).  

**Unresolved**:  
No evidence for g1 behavior when the cell is 0 in other positions (e.g., column 1 or 3).  

---

## Glyph g2  
**Evidence**:  
- Clicking **g2** always flips the clicked cell, regardless of its initial value (e.g., step 5: clicking G (1) → G becomes 0; step 6: clicking C (0) → C becomes 1).  

**Application**:  
When clicking a **g2** cell, flip it.  

**Unresolved**:  
No evidence for neighbor changes; rule is strictly self-flip.  

---

## Glyph g3  
**Evidence**:  
- Clicking **g3** when the cell is **1** flips it and the **right neighbor** (e.g., step 1: clicking E (1) → E and F flipped; step 7: clicking D (1) → D and E flipped).  

**Application**:  
When clicking a **g3** cell:  
- If the cell is **1**, flip it and the cell to its **right**.  
- If the cell is **0**, the effect is **untested** (no observations in this trajectory).  

**Unresolved**:  
No evidence for g3 behavior when the cell is **0**.  

---

### Summary of Rules  
- **g1**:  
  - **0**: Flip self.  
  - **1**: Flip self and left (column 2) or below (column 3).  
- **g2**: Always flip self.  
- **g3**:  
  - **1**: Flip self and right.  
  - **0**: Unknown (no data).  

**Trajectory IDs**: H14.  
**Limitations**:  
- g1 and g3 neighbor rules inferred from limited examples; may not generalize.  
- g3's 0-case rule is untested.
